import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    LLM_MODEL = os.getenv("LLM_MODEL", "mistral")
    ENDEE_DB_PATH = os.getenv("ENDEE_DB_PATH", "./data/endee_db")
    COLLECTION_NAME = os.getenv("COLLECTION_NAME", "docmind_knowledge")
    API_HOST = os.getenv("API_HOST", "0.0.0.0")
    API_PORT = int(os.getenv("API_PORT", "8000"))
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

settings = Settings()
