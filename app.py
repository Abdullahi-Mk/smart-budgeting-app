"""
Main application file for the Smart Budgeting App, built with an
Object-Oriented structure.
"""

import streamlit as st
import sys
import os
from datetime import datetime

# Add project root to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import all our new classes
from smart_budget.data.db_handler import DatabaseManager
from smart_budget.auth.auth import Authenticator
from smart_budget.components.ui_components import UIManager
from smart_budget.utils.utils import DataAnalyzer
from smart_budget.utils.charts import ChartGenerator
from smart_budget.utils.ai_insights import AIHelper
from smart_budget.utils.dummy_data import DummyDataGenerator


class SmartBudgetApp:
    """The main class for the Streamlit application."""

    def __init__(self):
        """Initialize all manager and helper objects."""
        self.db_manager = DatabaseManager()
        self.authenticator = Authenticator(self.db_manager)
        self.ui_manager = UIManager()
        self.analyzer = DataAnalyzer()
        self.charter = ChartGenerator()
        self.ai_helper = AIHelper()
        self.dummy_data_gen = DummyDataGenerator(self.db_manager)
        self._initialize_session_state()

    def _initialize_session_state(self):
        """Initialize session state variables if they don't exist."""
        if "splash_shown" not in st.session_state:
            st.session_state.splash_shown = False
        if "onboarding_step" not in st.session_state:
            st.session_state.onboarding_step = 1
        if "authenticated" not in st.session_state:
            st.session_state.authenticated = False

    def run(self):
        """The main method to run the application router."""
        if not st.session_state.splash_shown:
            self.ui_manager.show_splash_screen()
        elif st.session_state.onboarding_step < 3:
            self.ui_manager.show_onboarding_page(st.session_state.onboarding_step)
        elif not st.session_state.authenticated:
            self.authenticator.show_auth_page()
        else:
            self._render_main_app()

    def _render_main_app(self):
        """Renders the main multi-page application for authenticated users."""
        st.set_page_config(page_title="Smart Budget", layout="wide")
        st.sidebar.title(f"Welcome, {st.session_state.get('username', 'User')}!")

        menu_options = [
            "🏠 Dashboard",
            "➕ Add Expense",
            "🤖 AI Insights",
            "📊 Analytics",
        ]
        menu = st.sidebar.radio("Navigation", menu_options)

        if st.sidebar.button("🚪 Logout"):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()

        user_id = st.session_state.user_id
        page_methods = {
            "🏠 Dashboard": self._show_dashboard,
            "➕ Add Expense": self._show_add_expense,
            "🤖 AI Insights": self._show_ai_insights,
            "📊 Analytics": self._show_analytics_page,
        }
        page_methods[menu](user_id)

    # --- Page Rendering Methods (now part of the class) ---
    def _show_dashboard(self, user_id):
        st.title("💰 My Dashboard")
        df = self.db_manager.fetch_user_expenses(user_id)
        if df.empty:
            st.info("👋 Welcome! Add an expense or generate dummy data.")
            if st.button("🚀 Add Demonstration Data"):
                self.dummy_data_gen.add_dummy_data(user_id)
                st.rerun()
            return

        totals = self.analyzer.calculate_spending_totals(df)
        col1, col2 = st.columns(2)
        col1.metric("💰 Total Spent (All Time)", f"₦{totals['total']:,.2f}")
        col2.metric("📅 This Week's Spending", f"₦{totals['this_week']:,.2f}")
        st.divider()

        col1, col2 = st.columns(2)
        with col1:
            st.subheader("🕐 Recent Expenses")
            recent_expenses = self.analyzer.get_recent_expenses(df, 5)
            for index, row in recent_expenses.iterrows():
                c1, c2, c3 = st.columns([3, 2, 1])
                c1.text(f"{row['date'].strftime('%d %b')}: {row['description']}")
                c2.text(f"₦{row['amount']:,.2f}")
                if c3.button("🗑️", key=f"del_{row['id']}"):
                    self.db_manager.delete_expense(row["id"])
                    st.rerun()
                st.markdown("---")
        with col2:
            st.subheader("📊 Spending by Category")
            fig = self.charter.plot_category_breakdown(df)
            if fig:
                st.pyplot(fig)
            else:
                st.info("Add expenses in at least two categories to see a chart.")

    def _show_add_expense(self, user_id):
        st.title("➕ Add New Expense")
        with st.form("expense_form", clear_on_submit=True):
            col1, col2 = st.columns(2)
            with col1:
                date = st.date_input("📅 Date", value=datetime.now().date())
                category = st.selectbox(
                    "🏷️ Category",
                    [
                        "Food",
                        "Transport",
                        "Shopping",
                        "Entertainment",
                        "Bills",
                        "Health",
                        "Other",
                    ],
                )
                amount = st.number_input("💵 Amount", min_value=0.01, format="%.2f")
            with col2:
                description = st.text_input("📝 Description", placeholder="e.g., Lunch")
                mood = st.selectbox(
                    "😊 Mood", ["Happy", "Neutral", "Stressed", "Regretful"]
                )

            if st.form_submit_button(
                "💾 Save & Get AI Reflection", use_container_width=True
            ):
                self.db_manager.add_expense(
                    user_id, str(date), category, description, float(amount), mood
                )
                st.success("✅ Expense added!")
                with st.spinner("🤖 Generating AI reflection..."):
                    reflection = self.ai_helper.get_ai_reflection(
                        amount, category, mood
                    )
                    st.info(f"💡 AI Reflection: {reflection}")

    def _show_ai_insights(self, user_id):
        st.title("🤖 AI Financial Insights")
        df = self.db_manager.fetch_user_expenses(user_id)
        if len(df) < 3:
            st.info("Add at least 3 expenses to generate a summary.")
            return
        if st.button("🧠 Generate My Weekly Summary", use_container_width=True):
            with st.spinner("🤖 Analyzing your spending..."):
                summary = self.ai_helper.get_weekly_ai_summary(
                    self.analyzer.get_recent_expenses(df, 20)
                )
                st.markdown(summary)

    def _show_analytics_page(self, user_id):
        st.title("📊 Interactive Analytics")
        df_raw = self.db_manager.fetch_user_expenses(user_id)
        if df_raw.empty:
            st.info("Add some expenses to see your analytics.")
            return

        st.sidebar.header("Filters & Budgets")
        min_date, max_date = df_raw["date"].min().date(), df_raw["date"].max().date()
        date_range = st.sidebar.date_input(
            "Date Range",
            value=(min_date, max_date),
            min_value=min_date,
            max_value=max_date,
        )

        all_categories = df_raw["category"].unique().tolist()
        selected_categories = st.sidebar.multiselect(
            "Category", all_categories, default=all_categories
        )

        all_moods = df_raw["mood"].unique().tolist()
        selected_moods = st.sidebar.multiselect("Mood", all_moods, default=all_moods)

        monthly_budget = st.sidebar.number_input(
            "Monthly Budget (₦)", min_value=0.0, value=150000.0, step=1000.0
        )

        try:
            start_date, end_date = date_range
        except ValueError:
            st.error("Please select a valid date range.")
            return

        df_filtered = df_raw[
            (df_raw["date"].dt.date >= start_date)
            & (df_raw["date"].dt.date <= end_date)
            & (df_raw["category"].isin(selected_categories))
            & (df_raw["mood"].isin(selected_moods))
        ]

        if df_filtered.empty:
            st.warning("No data matches your filters.")
            return

        st.subheader("Key Performance Indicators (KPIs)")
        total_spent = df_filtered["amount"].sum()
        avg_daily_spend = total_spent / ((end_date - start_date).days + 1)
        top_category = df_filtered.groupby("category")["amount"].sum().idxmax()
        health = self.analyzer.financial_health_score(df_filtered, monthly_budget)

        kpi1, kpi2, kpi3 = st.columns(3)
        kpi1.metric("Total Spending", f"₦{total_spent:,.2f}")
        kpi2.metric("Avg. Daily Spend", f"₦{avg_daily_spend:,.2f}")
        kpi3.metric("Top Category", top_category)
        st.metric("Financial Health Score", f"{health}/100")

        csv = df_filtered.to_csv(index=False).encode("utf-8")
        st.download_button("📥 Download Data (CSV)", data=csv, file_name="expenses.csv")
        st.divider()

        st.subheader("Visualizations")
        c1, c2 = st.columns(2)
        c1.pyplot(self.charter.plot_monthly_trend(df_filtered))
        c2.pyplot(self.charter.plot_category_breakdown(df_filtered))
        st.pyplot(self.charter.plot_mood_spending(df_filtered))


if __name__ == "__main__":
    app = SmartBudgetApp()
    app.run()
