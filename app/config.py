import os

SALESFORCE_BASE_URL = os.getenv("SF_BASE_URL")
SALESFORCE_ACCESS_TOKEN = os.getenv("SF_ACCESS_TOKEN")

EMBEDDING_MODEL = "text-embedding-3-small"
LLM_MODEL = "gpt-4o-mini"

# Gemini (embeddings)
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Groq (generation)
GROQ_API_KEY = os.getenv("GROQ_API_KEY")


VECTOR_DB_PATH = "/vector_store"
TOP_K = 5

if not GEMINI_API_KEY:
    raise RuntimeError("GEMINI_API_KEY is not set")


if not GROQ_API_KEY:
    raise RuntimeError("GROQ_API_KEY is required for generation")
