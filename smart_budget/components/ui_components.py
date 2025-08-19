"""
Contains the UIManager class which handles the UI for the splash and
onboarding screens using an Object-Oriented approach.
"""

import streamlit as st
import time
from typing import NoReturn


class UIManager:
    """A class to manage the initial user interface components."""

    def __init__(self):
        """Initializes the UIManager."""
        # This class is stateless, so the constructor doesn't need to do much.
        pass

    def show_splash_screen(self) -> NoReturn:
        """
        Displays a minimalist, animated splash screen for a short duration.
        This method updates the session state and forces a rerun.
        """
        st.set_page_config(layout="centered", page_title="Loading...")
        # Minimalist CSS for the splash screen animation and styling
        st.markdown(
            """
            <style>
                @keyframes fadeIn { 0% { opacity: 0; } 100% { opacity: 1; } }
                .splash-container { display: flex; flex-direction: column; justify-content: center; align-items: center; height: 90vh; animation: fadeIn 1.5s ease-in-out; }
                .splash-logo { font-size: 5rem; margin-bottom: 1rem; }
                .splash-title { font-size: 2rem; font-weight: bold; }
            </style>
        """,
            unsafe_allow_html=True,
        )

        with st.container():
            st.markdown(
                """
                <div class="splash-container">
                    <div class="splash-logo">💰</div>
                    <div class="splash-title">Smart Budget</div>
                </div>
            """,
                unsafe_allow_html=True,
            )

        time.sleep(2)  # Show splash screen for 2 seconds
        st.session_state.splash_shown = True
        st.rerun()

    def show_onboarding_page(self, step: int) -> NoReturn:
        """
        Displays one of the two minimalist onboarding pages based on the step number.
        This method updates the session state and forces a rerun based on user interaction.

        :param step: The integer representing the current onboarding step (1 or 2).
        """
        st.set_page_config(layout="centered", page_title="Welcome")
        # CSS for consistent styling of onboarding pages
        st.markdown(
            """
            <style>
                .onboarding-container { display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; height: 80vh; }
                .onboarding-icon { font-size: 6rem; margin-bottom: 2rem; }
                .onboarding-header { font-size: 2.5rem; font-weight: bold; margin-bottom: 1rem; }
                .onboarding-text { font-size: 1.25rem; max-width: 500px; color: #666; }
                .stButton>button { width: 200px; height: 3rem; }
            </style>
        """,
            unsafe_allow_html=True,
        )

        # Onboarding Step 1: Track Spending
        if step == 1:
            st.markdown(
                """
                <div class="onboarding-container">
                    <div class="onboarding-icon">📊</div>
                    <div class="onboarding-header">Track Your Spending With Ease</div>
                    <p class="onboarding-text">Effortlessly log every expense and see exactly where your money goes. Clarity is the first step to financial control.</p>
                </div>
            """,
                unsafe_allow_html=True,
            )
            if st.button("Next →", use_container_width=True):
                st.session_state.onboarding_step = 2
                st.rerun()

        # Onboarding Step 2: AI Insights
        elif step == 2:
            st.markdown(
                """
                <div class="onboarding-container">
                    <div class="onboarding-icon">🤖</div>
                    <div class="onboarding-header">Gain Powerful AI Insights</div>
                    <p class="onboarding-text">Go beyond simple tracking. Our AI analyzes your habits to give you personalized tips and help you save smarter.</p>
                </div>
            """,
                unsafe_allow_html=True,
            )
            if st.button("Get Started", use_container_width=True):
                st.session_state.onboarding_step = 3  # Mark onboarding as complete
                st.rerun()
