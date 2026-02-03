"""
Configuration Module for TalentScout Hiring Assistant

This module contains configuration constants and settings used throughout the application.
Centralizing configuration here makes the app easier to maintain and modify.
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# ============== OPENAI CONFIGURATION ============== #

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")
OPENAI_TEMPERATURE = float(os.getenv("OPENAI_TEMPERATURE", "0.7"))
OPENAI_MAX_TOKENS = int(os.getenv("OPENAI_MAX_TOKENS", "500"))

# ============== APP CONFIGURATION ============== #

APP_TITLE = "TalentScout Hiring Assistant"
APP_ICON = "🤖"
APP_LAYOUT = "centered"

# ============== CANDIDATE INTERVIEW STEPS ============== #

INTERVIEW_STEPS = [
    "greeting",      # Step 0
    "name",          # Step 1
    "email",         # Step 2
    "phone",         # Step 3
    "experience",    # Step 4
    "role",          # Step 5
    "location",      # Step 6
    "tech_stack",    # Step 7
    "questions",     # Step 8
    "completion"     # Step 9
]

# ============== EXIT KEYWORDS ============== #

EXIT_KEYWORDS = ["exit", "quit", "bye", "goodbye", "no thanks", "thanks"]

# ============== FIELD PROMPTS ============== #

FIELD_PROMPTS = {
    1: "👤 What is your full name?",
    2: "📧 What is your email address?",
    3: "📱 What is your phone number?",
    4: "💼 How many years of experience do you have?",
    5: "🎯 What position(s) are you applying for?",
    6: "📍 What is your current location?",
    7: "🧑‍💻 Please list your tech stack (languages, frameworks, tools):"
}

# ============== ERROR MESSAGES ============== #

ERROR_MESSAGES = {
    "api_error": "❌ API Error: {error}",
    "auth_error": "❌ Authentication Error: Invalid API key. Please check your OpenAI API key.",
    "generic_error": "❌ Error: {error}",
    "no_api_key": "⚠️ OpenAI API key not found. Please set OPENAI_API_KEY environment variable."
}

# ============== SUCCESS MESSAGES ============== #

SUCCESS_MESSAGES = {
    "completion": """
    ✅ **Screening Complete!**
    
    Thank you for completing the TalentScout initial screening!
    
    **What happens next?**
    - Our recruitment team will review your profile within 48 hours
    - We will contact you via email or phone regarding next steps
    - Selected candidates will be invited for technical interviews
    """
}

# ============== VALIDATION RULES ============== #

VALIDATION_RULES = {
    "name": {"min_length": 2, "max_length": 100},
    "email": {"pattern": r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"},
    "phone": {"pattern": r"^[+]?[(]?[0-9]{1,4}[)]?[-\s.]?[(]?[0-9]{1,4}[)]?[-\s.]?[0-9]{1,9}$"},
    "experience": {"min_value": 0, "max_value": 70},
}
