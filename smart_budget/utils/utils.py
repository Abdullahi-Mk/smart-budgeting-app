"""
Contains the DataAnalyzer class which handles all data analysis and
KPI calculations using an Object-Oriented approach.
"""

import pandas as pd
from typing import Dict
from datetime import datetime, timedelta


class DataAnalyzer:
    """A class to handle data analysis and KPI calculations."""

    def __init__(self):
        """Initializes the DataAnalyzer."""
        # This class is stateless, so the constructor is simple.
        pass

    def calculate_spending_totals(self, df: pd.DataFrame) -> Dict[str, float]:
        """
        Calculates total and current week's spending from a DataFrame.

        :param df: A DataFrame with expense data.
        :return: A dictionary containing 'total' and 'this_week' spending.
        """
        if df.empty:
            return {"total": 0.0, "this_week": 0.0}
        total_spent = df["amount"].sum()
        today = datetime.now().date()
        start_of_week = today - timedelta(days=today.weekday())
        weekly_df = df[df["date"].dt.date >= start_of_week]
        this_week_spent = weekly_df["amount"].sum()
        return {"total": round(total_spent, 2), "this_week": round(this_week_spent, 2)}

    def get_recent_expenses(self, df: pd.DataFrame, limit: int = 10) -> pd.DataFrame:
        """
        Returns the most recent expenses from a DataFrame.

        :param df: A sorted DataFrame of expenses.
        :param limit: The maximum number of recent expenses to return.
        :return: A DataFrame containing the most recent expenses.
        """
        return df.head(limit)

    def financial_health_score(self, df: pd.DataFrame, monthly_budget: float) -> int:
        """
        Calculates a financial health score (0-100) based on spending vs. a prorated budget.

        :param df: A DataFrame of expenses for the period.
        :param monthly_budget: The user's declared monthly budget.
        :return: An integer score from 0 to 100.
        """
        if df.empty or monthly_budget <= 0:
            return 100
        days_in_period = (df["date"].max() - df["date"].min()).days + 1
        prorated_budget = (monthly_budget / 30) * days_in_period
        if prorated_budget == 0:
            return 0
        total_spent = df["amount"].sum()
        ratio = total_spent / prorated_budget
        return max(0, 100 - int(ratio * 100))
