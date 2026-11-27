from collections.abc import Iterator
from pathlib import Path

import pytest
from pydantic import ValidationError

from backend.config import DEFAULT_PERSONAS_DIR, Settings

ENV_VARS = (
    "LOG_LEVEL",
    "DATABASE_URL",
    "PERSONAS_DIR",
    "DEFAULT_PERSONA_ID",
    "LLM_PROVIDER",
    "LLM_MODEL",
    "DB_HEALTH_TIMEOUT_SECONDS",
)


@pytest.fixture(autouse=True)
def clean_env(monkeypatch: pytest.MonkeyPatch) -> Iterator[None]:
    for name in ENV_VARS:
        monkeypatch.delenv(name, raising=False)
    yield


def test_defaults() -> None:
    settings = Settings(_env_file=None)

    assert settings.log_level == "INFO"
    assert settings.database_url == "postgresql+psycopg://twin:twin@localhost:5432/twin"
    assert settings.personas_dir == DEFAULT_PERSONAS_DIR
    assert settings.default_persona_id == "python"
    assert settings.llm_provider == "fake"
    assert settings.llm_model == "fake-model"
    assert settings.db_health_timeout_seconds == 2


def test_default_personas_dir_points_at_repo_personas() -> None:
    assert Path(__file__).resolve().parents[2] / "personas" == DEFAULT_PERSONAS_DIR
    assert DEFAULT_PERSONAS_DIR.is_dir()


def test_environment_overrides_defaults(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setenv("DEFAULT_PERSONA_ID", "java")
    monkeypatch.setenv("PERSONAS_DIR", str(tmp_path))
    monkeypatch.setenv("DB_HEALTH_TIMEOUT_SECONDS", "5")

    settings = Settings(_env_file=None)

    assert settings.default_persona_id == "java"
    assert settings.personas_dir == tmp_path
    assert settings.db_health_timeout_seconds == 5


def test_dotenv_file_is_read_and_unrelated_keys_ignored(tmp_path: Path) -> None:
    env_file = tmp_path / ".env"
    env_file.write_text("LLM_MODEL=from-dotenv\nPOSTGRES_USER=twin\n", encoding="utf-8")

    settings = Settings(_env_file=env_file)

    assert settings.llm_model == "from-dotenv"


def test_invalid_log_level_is_rejected() -> None:
    with pytest.raises(ValidationError, match="log_level"):
        Settings(_env_file=None, log_level="LOUD")


def test_non_positive_health_timeout_is_rejected() -> None:
    with pytest.raises(ValidationError, match="db_health_timeout_seconds"):
        Settings(_env_file=None, db_health_timeout_seconds=0)
