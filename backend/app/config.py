"""
Application Configuration — Loads settings from environment variables.
Handles API keys, timeouts, LLM model selection, and scoring weights.
"""

import os
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()


class Settings(BaseSettings):
    """Application-wide settings loaded from .env or environment."""

    # --- API Keys ---
    CEREBRAS_API_KEY: str = os.getenv("CEREBRAS_API_KEY", "")
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    NEWS_API_KEY: str = os.getenv("NEWS_API_KEY", "")
    SERP_API_KEY: str = os.getenv("SERP_API_KEY", "")

    # --- Runtime Config ---
    REQUEST_TIMEOUT: int = int(os.getenv("REQUEST_TIMEOUT", "15"))
    MAX_ANALYSIS_TIME: int = int(os.getenv("MAX_ANALYSIS_TIME", "60"))

    # --- LLM Config (Cerebras) ---
    CEREBRAS_BASE_URL: str = os.getenv("CEREBRAS_BASE_URL", "https://api.cerebras.ai/v1")
    LLM_MODEL: str = os.getenv("LLM_MODEL", "llama-3.3-70b")
    LLM_TEMPERATURE: float = float(os.getenv("LLM_TEMPERATURE", "0.3"))
    LLM_MAX_TOKENS: int = int(os.getenv("LLM_MAX_TOKENS", "4096"))

    # --- Scoring Weights ---
    WEIGHT_WEBSITE_SIGNALS: float = 0.25
    WEIGHT_NEWS_SIGNALS: float = 0.20
    WEIGHT_HIRING_SIGNALS: float = 0.25
    WEIGHT_TECH_SIGNALS: float = 0.30

    class Config:
        env_file = ".env"
        extra = "allow"


settings = Settings()
