"""
Contains the DatabaseManager class which handles all database operations
for both users and expenses using an Object-Oriented approach.
"""

import sqlite3
import pandas as pd
from typing import Optional, List, Tuple


class DatabaseManager:
    """A class to manage all interactions with the SQLite databases."""

    def __init__(self, users_db: str = "users.db", expenses_db: str = "expenses.db"):
        """
        Initializes the DatabaseManager, sets database file paths,
        and ensures the necessary tables are created.

        :param users_db: The file path for the users database.
        :param expenses_db: The file path for the expenses database.
        """
        self.users_db = users_db
        self.expenses_db = expenses_db
        self._create_tables()

    def _execute_query(
        self, db_name: str, query: str, params: tuple = (), fetch: Optional[str] = None
    ):
        """
        A private helper method to execute database queries safely.
        It handles the connection, execution, and closing of the connection.

        :param db_name: The name of the database to connect to.
        :param query: The SQL query string to execute.
        :param params: A tuple of parameters to pass to the query.
        :param fetch: A string indicating the fetch type ('one' or 'all').
        :return: The result of the fetch operation or None.
        """
        try:
            with sqlite3.connect(db_name) as conn:
                cursor = conn.cursor()
                cursor.execute(query, params)
                if fetch == "one":
                    return cursor.fetchone()
                if fetch == "all":
                    return cursor.fetchall()
                conn.commit()
        except sqlite3.Error as e:
            print(f"Database error: {e}")
            return None

    def _create_tables(self):
        """A private method to create the users and expenses tables if they don't exist."""
        user_table_query = """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL
            )
        """
        expenses_table_query = """
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                date TEXT NOT NULL,
                category TEXT NOT NULL,
                description TEXT,
                amount REAL NOT NULL,
                mood TEXT
            )
        """
        self._execute_query(self.users_db, user_table_query)
        self._execute_query(self.expenses_db, expenses_table_query)

    # --- User Management Methods ---
    def create_user(self, username: str, email: str, password_hash: str) -> bool:
        """Adds a new user to the database."""
        query = "INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)"
        try:
            self._execute_query(self.users_db, query, (username, email, password_hash))
            return True
        except sqlite3.IntegrityError:
            return False

    def verify_user(self, email: str, password_hash: str) -> Optional[Tuple]:
        """Verifies a user's credentials."""
        query = "SELECT id, username FROM users WHERE email = ? AND password_hash = ?"
        return self._execute_query(
            self.users_db, query, (email, password_hash), fetch="one"
        )

    # --- Expense Management Methods ---
    def add_expense(
        self,
        user_id: int,
        date: str,
        category: str,
        description: str,
        amount: float,
        mood: str,
    ):
        """Adds a new expense for a user."""
        query = "INSERT INTO expenses (user_id, date, category, description, amount, mood) VALUES (?, ?, ?, ?, ?, ?)"
        self._execute_query(
            self.expenses_db,
            query,
            (user_id, date, category, description, amount, mood),
        )

    def fetch_user_expenses(self, user_id: int) -> pd.DataFrame:
        """Fetches all expenses for a user and returns a DataFrame."""
        with sqlite3.connect(self.expenses_db) as conn:
            query = "SELECT id, date, category, description, amount, mood FROM expenses WHERE user_id = ? ORDER BY date DESC"
            df = pd.read_sql_query(query, conn, params=(user_id,))
            if not df.empty:
                df["date"] = pd.to_datetime(df["date"])
            return df

    def delete_expense(self, expense_id: int):
        """Deletes an expense by its ID."""
        query = "DELETE FROM expenses WHERE id = ?"
        self._execute_query(self.expenses_db, query, (expense_id,))
