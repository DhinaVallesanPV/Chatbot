import os
from dotenv import load_dotenv

load_dotenv()

# LLM Provider API Keys
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Response Mode
RESPONSE_MODE = "concise" # "concise" or "detailed"

# Embedding Model
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

# Web Search
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")