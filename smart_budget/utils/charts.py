"""
Contains the ChartGenerator class which handles the creation of all
Matplotlib charts for the application using an Object-Oriented approach.
"""

import pandas as pd
import matplotlib.pyplot as plt
from typing import Optional


class ChartGenerator:
    """A class to handle the generation of all Matplotlib charts."""

    def __init__(self):
        """Initializes the ChartGenerator."""
        # This class is stateless, so the constructor is simple.
        pass

    def plot_category_breakdown(self, df: pd.DataFrame) -> Optional[plt.Figure]:
        """
        Plots a donut chart showing the spending distribution by category.

        :param df: A DataFrame with expense data.
        :return: A Matplotlib Figure object, or None if there's not enough data.
        """
        if df.empty or df["amount"].sum() == 0:
            return None
        category_totals = df.groupby("category")["amount"].sum()
        if len(category_totals) < 2:
            return None

        fig, ax = plt.subplots()
        ax.pie(
            category_totals,
            labels=category_totals.index,
            autopct="%1.1f%%",
            startangle=90,
            pctdistance=0.85,
            wedgeprops=dict(width=0.4, edgecolor="w"),
        )
        ax.set_title("Spending by Category")
        return fig

    def plot_monthly_trend(self, df: pd.DataFrame) -> Optional[plt.Figure]:
        """
        Plots a line chart showing total spending per month.

        :param df: A DataFrame with expense data.
        :return: A Matplotlib Figure object, or None if there's not enough data.
        """
        if df.empty:
            return None
        monthly_totals = df.set_index("date")["amount"].resample("M").sum()
        if len(monthly_totals) < 2:
            return None

        fig, ax = plt.subplots()
        ax.plot(monthly_totals.index, monthly_totals.values, marker="o", linestyle="-")
        ax.set_title("Monthly Spending Trend")
        ax.set_xlabel("Month")
        ax.set_ylabel("Amount Spent (₦)")
        ax.grid(True, linestyle="--", linewidth=0.5)
        plt.xticks(rotation=45)
        plt.tight_layout()
        return fig

    def plot_mood_spending(self, df: pd.DataFrame) -> Optional[plt.Figure]:
        """
        Plots a bar chart showing the total amount spent per mood.

        :param df: A DataFrame with expense data.
        :return: A Matplotlib Figure object, or None if there's no data.
        """
        if df.empty or "mood" not in df.columns:
            return None
        mood_totals = df.groupby("mood")["amount"].sum().sort_values(ascending=False)
        if mood_totals.empty:
            return None

        fig, ax = plt.subplots()
        mood_totals.plot(
            kind="bar", ax=ax, color=["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728"]
        )
        ax.set_title("Spending by Mood")
        ax.set_xlabel("Mood")
        ax.set_ylabel("Total Amount Spent (₦)")
        plt.xticks(rotation=0)
        plt.tight_layout()
        return fig
