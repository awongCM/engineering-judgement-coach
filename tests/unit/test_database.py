import logging

import pytest
from sqlalchemy import create_engine, text

from backend.persistence.database import create_db_engine, create_session_factory, ping_database

UNREACHABLE_URL = "postgresql+psycopg://twin:twin@127.0.0.1:1/twin"


def test_engine_uses_psycopg_driver_without_connecting() -> None:
    engine = create_db_engine(UNREACHABLE_URL, connect_timeout_seconds=1)

    assert engine.url.drivername == "postgresql+psycopg"
    engine.dispose()


def test_ping_succeeds_against_reachable_database() -> None:
    engine = create_engine("sqlite://")

    assert ping_database(engine) is True


def test_ping_fails_gracefully_and_logs_warning(caplog: pytest.LogCaptureFixture) -> None:
    engine = create_db_engine(UNREACHABLE_URL, connect_timeout_seconds=1)

    with caplog.at_level(logging.WARNING, logger="backend.persistence.database"):
        assert ping_database(engine) is False

    assert "database ping failed" in caplog.text
    engine.dispose()


def test_session_factory_produces_working_sessions() -> None:
    session_factory = create_session_factory(create_engine("sqlite://"))

    with session_factory() as session:
        assert session.execute(text("SELECT 1")).scalar_one() == 1
