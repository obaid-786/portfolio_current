
"""
Application configuration.

Loads settings from environment variables using pydantic-settings.
Provides a single cached get_settings() accessor.

Compatible with local development and Vercel deployment.
"""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Central application settings loaded from environment variables."""

    # --- General ---
    app_name: str = "Obaidullah Siddiqui — Portfolio"
    environment: str = "production"
    debug: bool = False

    # Set SITE_URL in Vercel environment variables.
    site_url: str = "http://127.0.0.1:8000"

    # --- SMTP / Email configuration ---
    smtp_host: str = "smtp.gmail.com"
    smtp_port: int = 587
    smtp_user: str = ""
    smtp_password: str = ""
    smtp_from: str = ""

    # Contact form recipient
    contact_recipient: str = "obaidsid0@gmail.com"

    # Enable email sending only when SMTP credentials are configured.
    email_enabled: bool = True

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    """Return a cached Settings instance."""
    return Settings()
