"""
Configuration file for PDF Knowledge Assistant
"""
import os
from typing import List
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API Keys
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Database Configuration
DB_URL = os.getenv("DB_URL", "postgresql+psycopg://ai:ai@localhost:5532/ai")

# PDF Configuration
PDF_URLS = os.getenv("PDF_URLS", "https://phi-public.s3.amazonaws.com/recipes/ThaiRecipes.pdf")
if isinstance(PDF_URLS, str):
    PDF_URLS = [PDF_URLS]

# Vector Database Configuration
VECTOR_COLLECTION = os.getenv("VECTOR_COLLECTION", "recipes")

# Storage Configuration
STORAGE_TABLE = os.getenv("STORAGE_TABLE", "pdf_assistant")

# Assistant Configuration
SHOW_TOOL_CALLS = os.getenv("SHOW_TOOL_CALLS", "true").lower() == "true"
SEARCH_KNOWLEDGE = os.getenv("SEARCH_KNOWLEDGE", "true").lower() == "true"
READ_CHAT_HISTORY = os.getenv("READ_CHAT_HISTORY", "true").lower() == "true"

# Validation
def validate_config():
    """Validate that required configuration is present"""
    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY environment variable is required")
    
    if not DB_URL:
        raise ValueError("DB_URL environment variable is required")
    
    if not PDF_URLS:
        raise ValueError("At least one PDF_URL is required")
    
    print("✅ Configuration validated successfully!")
    return True
