"""
Configuration Module

Owen: Load settings from environment variables.
Use .env file for local development.
"""

from pydantic import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment."""

    # App settings
    app_name: str = "Live Tennis Tracker"
    debug: bool = False

    # Polling settings
    poll_interval: int = 30  # seconds
    max_retries: int = 3

    # Notification settings
    notification_enabled: bool = True
    alert_on_upset: bool = True
    alert_on_tiebreak: bool = True
    alert_on_match_point: bool = True

    # API settings (if using real APIs later)
    api_key: Optional[str] = None
    api_base_url: str = "https://api.tennis.com"

    # Logging
    log_level: str = "INFO"
    log_file: Optional[str] = None

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


# Create global settings instance
settings = Settings()


# Example usage:
# from config import settings
# if settings.debug:
#     print("Debug mode!")
