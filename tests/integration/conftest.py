from collections.abc import Iterator

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from backend.api.dependencies import get_db_ping
from backend.config import Settings
from backend.main import create_app

UNREACHABLE_DATABASE_URL = "postgresql+psycopg://twin:twin@127.0.0.1:1/twin"


@pytest.fixture
def settings() -> Settings:
    return Settings(
        _env_file=None,
        database_url=UNREACHABLE_DATABASE_URL,
        db_health_timeout_seconds=1,
    )


@pytest.fixture
def app(settings: Settings) -> FastAPI:
    application = create_app(settings)
    application.dependency_overrides[get_db_ping] = lambda: lambda: True
    return application


@pytest.fixture
def client(app: FastAPI) -> Iterator[TestClient]:
    with TestClient(app) as test_client:
        yield test_client
