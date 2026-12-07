"""Application configuration and logging."""

import logging
import os
from pathlib import Path

from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parent.parent

load_dotenv(PROJECT_ROOT / ".env")


class Config:
    """Manage application configuration."""

    def __init__(self):
        self.groq_api_key = os.getenv("GROQ_API_KEY", "").strip()
        self.model = os.getenv(
            "GROQ_MODEL",
            "openai/gpt-oss-20b"
        )
        self.default_session_name = os.getenv(
            "DEFAULT_SESSION_NAME",
            "chat"
        )
        self.log_level = os.getenv("LOG_LEVEL", "INFO").upper()

    @classmethod
    def from_env(cls):
        """Load and validate configuration."""

        config = cls()

        if not config.groq_api_key:
            raise ValueError("GROQ_API_KEY is missing from .env")

        return config


def setup_logging(log_level: str) -> logging.Logger:
    """Configure application logging."""

    logging.basicConfig(
        level=getattr(logging, log_level, logging.INFO),
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )

    return logging.getLogger("ai_chatbot")