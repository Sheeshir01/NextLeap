"""Application Configuration"""
import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    """Application Settings"""
    
    # Environment
    ENV: str = os.getenv("PYTHON_ENV", "development")
    DEBUG: bool = ENV == "development"
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    
    # API
    API_TITLE: str = "NextLeap API"
    API_VERSION: str = "1.0.0"
    API_DESCRIPTION: str = "AI-powered career recommendation platform"
    
    # CORS
    CORS_ORIGINS: list = ["*"]
    CORS_CREDENTIALS: bool = True
    CORS_METHODS: list = ["*"]
    CORS_HEADERS: list = ["*"]
    
    # Gemini
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    
    # Data paths
    DATA_DIR: str = os.path.join(os.path.dirname(__file__), "../../../data")
    DATASETS_DIR: str = os.path.join(DATA_DIR, "datasets")
    MODELS_DIR: str = os.path.join(DATA_DIR, "models")


settings = Settings()
