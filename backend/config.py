"""Environment-driven application configuration."""

from pathlib import Path
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PERSONAS_DIR = PROJECT_ROOT / "personas"

LogLevel = Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]


class Settings(BaseSettings):
    """Reads environment variables and an optional `.env` file in the working directory."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    log_level: LogLevel = "INFO"
    database_url: str = "postgresql+psycopg://twin:twin@localhost:5432/twin"
    personas_dir: Path = DEFAULT_PERSONAS_DIR
    default_persona_id: str = "python"
    llm_provider: str = "fake"
    llm_model: str = "fake-model"
    db_health_timeout_seconds: int = Field(default=2, gt=0)
