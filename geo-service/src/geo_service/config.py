from pathlib import Path
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    """Settings read from GEO_* environment variables or the .env file."""

    model_config = SettingsConfigDict(
        env_prefix="GEO_", env_file=PROJECT_ROOT / ".env", extra="ignore"
    )

    database_url: str = f"sqlite:///{PROJECT_ROOT / 'data' / 'geo.db'}"
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"


settings = Settings()
