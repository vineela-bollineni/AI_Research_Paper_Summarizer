import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Load Gemini Model
model = genai.GenerativeModel("gemini-2.5-flash")


def generate_summary(prompt):
    """
    Generates summary using Google Gemini AI.

    Parameters:
        prompt (str): Refined prompt generated from prompt_engineering.py

    Returns:
        str: AI-generated summary
    """

    try:
        response = model.generate_content(prompt)

        return response.text

    except Exception as e:
        return f"Error: {e}"