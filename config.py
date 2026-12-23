"""Application configuration and safe environment loading."""
import os
from dotenv import load_dotenv

load_dotenv()

APP_TITLE = "AI Content Generator"
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "").strip()
MAX_TOPIC_LENGTH = 500
MAX_INSTRUCTIONS_LENGTH = 1000

CONTENT_TYPES = ("Blog Post", "Social Media Caption")
TONES = ("Professional", "Friendly", "Informative", "Creative", "Persuasive", "Casual", "Formal")
