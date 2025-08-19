"""
Contains the Authenticator class which handles user login and signup logic
using an Object-Oriented approach.
"""

import streamlit as st
import hashlib
from typing import Optional, Tuple

# We no longer need to import sqlite3 here, as the db_manager handles it.


class Authenticator:
    """A class to handle user authentication logic and UI."""

    def __init__(self, db_manager):
        """
        Initializes the Authenticator with a database manager instance.

        :param db_manager: An instance of the DatabaseManager class.
        """
        self.db_manager = db_manager

    def _hash_password(self, password: str) -> str:
        """
        A private method to hash passwords using SHA-256.

        :param password: The plain-text password.
        :return: The hexadecimal hash of the password.
        """
        return hashlib.sha256(password.encode()).hexdigest()

    def login(self, email: str, password: str) -> Optional[Tuple]:
        """
        Handles the user login process by hashing the password and
        calling the database manager to verify the credentials.

        :param email: The user's email.
        :param password: The user's plain-text password.
        :return: User data tuple (id, username) if login is successful, else None.
        """
        password_hash = self._hash_password(password)
        return self.db_manager.verify_user(email, password_hash)

    def signup(self, username: str, email: str, password: str) -> bool:
        """
        Handles the user signup process by hashing the password and
        calling the database manager to create the user.

        :param username: The user's chosen username.
        :param email: The user's email.
        :param password: The user's plain-text password.
        :return: True if signup is successful, False otherwise.
        """
        password_hash = self._hash_password(password)
        return self.db_manager.create_user(username, email, password_hash)

    def show_auth_page(self):
        """Displays the login and signup UI components in Streamlit."""
        st.title("Welcome to 💰 Smart Budget")
        st.write(
            "Your personal AI-powered finance tracker. Login or sign up to continue."
        )
        tab1, tab2 = st.tabs(["🔑 Login", "📝 Sign Up"])

        with tab1:
            with st.form("login_form"):
                email = st.text_input("📧 Email")
                password = st.text_input("🔒 Password", type="password")
                if st.form_submit_button("Login", use_container_width=True):
                    if not email or not password:
                        st.error("⚠️ Please fill in all fields.")
                    else:
                        user_data = self.login(email, password)
                        if user_data:
                            st.session_state.authenticated = True
                            st.session_state.user_id = user_data[0]
                            st.session_state.username = user_data[1]
                            st.rerun()
                        else:
                            st.error("❌ Invalid email or password.")

        with tab2:
            with st.form("signup_form"):
                username = st.text_input("👤 Username")
                email = st.text_input("📧 Email Address")
                password = st.text_input("🔒 Create Password", type="password")
                confirm_password = st.text_input("🔒 Confirm Password", type="password")
                if st.form_submit_button("Sign Up", use_container_width=True):
                    if not all([username, email, password, confirm_password]):
                        st.error("⚠️ Please fill in all fields.")
                    elif password != confirm_password:
                        st.error("❌ Passwords do not match.")
                    elif len(password) < 6:
                        st.error("⚠️ Password must be at least 6 characters.")
                    else:
                        if self.signup(username, email, password):
                            st.success("✅ Account created! Please log in.")
                        else:
                            st.error("❌ An account with this email already exists.")
