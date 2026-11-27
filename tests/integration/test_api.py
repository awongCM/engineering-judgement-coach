from pathlib import Path

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from backend import __version__
from backend.api.dependencies import get_db_ping
from backend.config import Settings
from backend.main import create_app
from backend.personas.errors import PersonaConfigError, UnknownPersonaError
from backend.providers.base import LLMProviderError
from tests.persona_factory import make_persona_data, write_persona


def test_health_reports_ok(client: TestClient) -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "version": __version__,
        "database": "ok",
        "personas_loaded": 2,
    }


def test_health_reports_degraded_when_database_ping_fails(app: FastAPI, client: TestClient) -> None:
    app.dependency_overrides[get_db_ping] = lambda: lambda: False

    response = client.get("/health")

    assert response.status_code == 503
    assert response.json()["status"] == "degraded"
    assert response.json()["database"] == "unavailable"


def test_health_uses_real_ping_against_unreachable_database(settings: Settings) -> None:
    with TestClient(create_app(settings)) as client:
        response = client.get("/health")

    assert response.status_code == 503
    assert response.json()["database"] == "unavailable"


def test_lists_persona_summaries(client: TestClient) -> None:
    response = client.get("/personas")

    assert response.status_code == 200
    body = response.json()
    assert [persona["id"] for persona in body] == ["java", "python"]
    assert set(body[0]) == {
        "id",
        "version",
        "display_name",
        "language",
        "runtime",
        "primary_framework",
        "summary",
    }


@pytest.mark.parametrize(
    ("persona_id", "runtime"), [("java", "JVM (HotSpot)"), ("python", "CPython")]
)
def test_gets_full_persona_definition(client: TestClient, persona_id: str, runtime: str) -> None:
    response = client.get(f"/personas/{persona_id}")

    assert response.status_code == 200
    body = response.json()
    assert body["id"] == persona_id
    assert body["runtime"] == runtime
    assert body["version"] == "1.0.0"
    assert len(body["exercises"]) == 3
    assert body["concurrency_model"]["key_concepts"]


def test_unknown_persona_returns_404(client: TestClient) -> None:
    response = client.get("/personas/go")

    assert response.status_code == 404
    assert response.json() == {"detail": "Unknown persona 'go'. Available: java, python"}


@pytest.mark.parametrize("persona_id", ["Java", "java!", "1java"])
def test_malformed_persona_id_returns_422(client: TestClient, persona_id: str) -> None:
    assert client.get(f"/personas/{persona_id}").status_code == 422


def test_startup_fails_on_invalid_persona_directory(settings: Settings, tmp_path: Path) -> None:
    write_persona(tmp_path, "jvm", make_persona_data("java"))
    bad_settings = settings.model_copy(update={"personas_dir": tmp_path})

    with pytest.raises(PersonaConfigError), TestClient(create_app(bad_settings)):
        pass


def test_startup_fails_on_unregistered_default_persona(settings: Settings) -> None:
    bad_settings = settings.model_copy(update={"default_persona_id": "go"})

    with pytest.raises(UnknownPersonaError), TestClient(create_app(bad_settings)):
        pass


def test_startup_fails_on_unsupported_llm_provider(settings: Settings) -> None:
    bad_settings = settings.model_copy(update={"llm_provider": "openai"})

    with pytest.raises(LLMProviderError), TestClient(create_app(bad_settings)):
        pass
