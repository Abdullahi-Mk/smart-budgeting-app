"""
Contains the DummyDataGenerator class which handles the creation of
sample data for demonstration purposes using an Object-Oriented approach.
"""

from datetime import datetime, timedelta


class DummyDataGenerator:
    """A class to generate and add dummy data to the database."""

    def __init__(self, db_manager):
        """
        Initializes the DummyDataGenerator with a database manager instance.

        :param db_manager: An instance of the DatabaseManager class.
        """
        self.db_manager = db_manager

    def add_dummy_data(self, user_id: int):
        """
        Adds a predefined set of dummy expense data for a given user.
        This method calls the db_manager to insert the records.
        """
        dummy_expenses = [
            {
                "date": (datetime.now() - timedelta(days=45)).strftime("%Y-%m-%d"),
                "category": "Food",
                "description": "Groceries from ShopRite",
                "amount": 22500.50,
                "mood": "Neutral",
            },
            {
                "date": (datetime.now() - timedelta(days=40)).strftime("%Y-%m-%d"),
                "category": "Transport",
                "description": "Uber to work",
                "amount": 3200.00,
                "mood": "Stressed",
            },
            {
                "date": (datetime.now() - timedelta(days=35)).strftime("%Y-%m-%d"),
                "category": "Shopping",
                "description": "New shirt from Jumia",
                "amount": 15000.00,
                "mood": "Happy",
            },
            {
                "date": (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d"),
                "category": "Bills",
                "description": "Monthly internet subscription",
                "amount": 18000.00,
                "mood": "Neutral",
            },
            {
                "date": (datetime.now() - timedelta(days=25)).strftime("%Y-%m-%d"),
                "category": "Entertainment",
                "description": "Cinema tickets at Silverbird",
                "amount": 7500.00,
                "mood": "Happy",
            },
            {
                "date": (datetime.now() - timedelta(days=20)).strftime("%Y-%m-%d"),
                "category": "Food",
                "description": "Lunch with a client",
                "amount": 12350.00,
                "mood": "Neutral",
            },
            {
                "date": (datetime.now() - timedelta(days=15)).strftime("%Y-%m-%d"),
                "category": "Health",
                "description": "Pharmacy purchase",
                "amount": 5500.75,
                "mood": "Stressed",
            },
            {
                "date": (datetime.now() - timedelta(days=10)).strftime("%Y-%m-%d"),
                "category": "Transport",
                "description": "Fuel for the car",
                "amount": 25000.00,
                "mood": "Regretful",
            },
            {
                "date": (datetime.now() - timedelta(days=5)).strftime("%Y-%m-%d"),
                "category": "Food",
                "description": "Dinner at a restaurant",
                "amount": 19800.00,
                "mood": "Happy",
            },
            {
                "date": (datetime.now() - timedelta(days=2)).strftime("%Y-%m-%d"),
                "category": "Shopping",
                "description": "Online course subscription",
                "amount": 35000.00,
                "mood": "Happy",
            },
        ]

        # Use a dictionary unpacking trick (**) to pass the expense details
        # as keyword arguments to the add_expense method.
        for expense in dummy_expenses:
            self.db_manager.add_expense(user_id=user_id, **expense)
