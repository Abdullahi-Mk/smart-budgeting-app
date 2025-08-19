"""
Contains the AIHelper class which handles all interactions with the
Google Gemini AI model using an Object-Oriented approach.
"""

import os
import google.generativeai as genai
from dotenv import load_dotenv
import pandas as pd
from typing import Optional


class AIHelper:
    """A class to handle all interactions with the Gemini AI model."""

    def __init__(self):
        """
        Initializes the AIHelper by loading the environment variables,
        configuring the API key, and setting up the generative model.
        """
        load_dotenv()
        self.model = None
        try:
            api_key = os.environ.get("GEMINI_API_KEY")
            if not api_key:
                raise ValueError("GEMINI_API_KEY not found in .env file.")
            genai.configure(api_key=api_key)
            self.model = genai.GenerativeModel("gemini-1.5-flash")
        except (ValueError, TypeError) as e:
            print(f"Warning: AI features disabled. {e}")
        except Exception as e:
            print(f"An unexpected error occurred during AI Helper initialization: {e}")

    def get_ai_reflection(self, amount: float, category: str, mood: str) -> str:
        """
        Generates a brief, insightful reflection on a single expense.

        :param amount: The monetary value of the expense.
        :param category: The category of the expense.
        :param mood: The user's reported mood about the purchase.
        :return: A string containing the AI-generated reflection.
        """
        if not self.model:
            return "AI model is not configured. Please check your API key."

        prompt = f"Analyze this expense: ₦{amount:.2f} on {category} while feeling {mood}. Provide a short, encouraging, one-sentence reflection (max 25 words)."
        try:
            response = self.model.generate_content(prompt)
            return response.text.strip().replace("*", "")
        except Exception as e:
            print(f"Error generating AI reflection: {e}")
            return "Could not generate an AI reflection at this time."

    def get_weekly_ai_summary(self, expenses_df: pd.DataFrame) -> str:
        """
        Generates a weekly summary and provides actionable tips based on recent expenses.

        :param expenses_df: A Pandas DataFrame containing recent expense data.
        :return: A string containing the AI-generated weekly summary in Markdown format.
        """
        if not self.model:
            return "AI model is not configured. Please check your API key."
        if expenses_df.empty:
            return "Not enough data to generate a summary."

        expenses_str = expenses_df.to_string(index=False, header=True)
        prompt = f"""
        You are a friendly financial advisor. Analyze the user's recent expenses below.
        Provide a concise summary in Markdown with this structure:
        1.  **Overall Summary**: A 2-3 sentence overview of their spending pattern.
        2.  **Positive Highlight**: Mention one thing they did well (e.g., controlled spending).
        3.  **Area for Improvement**: Gently point out one area for improvement (e.g., high spending on a category).
        4.  **Actionable Tip**: Give one clear, simple tip for the upcoming week.

        Keep the tone supportive and encouraging. Here is the data:
        {expenses_str}
        """
        try:
            response = self.model.generate_content(prompt)
            return response.text.strip()
        except Exception as e:
            print(f"Error generating AI summary: {e}")
            return "Could not generate an AI summary at this time."
