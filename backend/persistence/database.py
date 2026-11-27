"""Database engine and session construction. Tables and migrations arrive in Milestone 2."""

import logging

from sqlalchemy import Engine, create_engine, text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session, sessionmaker

logger = logging.getLogger(__name__)


def create_db_engine(database_url: str, connect_timeout_seconds: int) -> Engine:
    """Create a lazily connecting PostgreSQL engine (psycopg `connect_timeout` applies)."""
    return create_engine(
        database_url,
        pool_pre_ping=True,
        connect_args={"connect_timeout": connect_timeout_seconds},
    )


def create_session_factory(engine: Engine) -> sessionmaker[Session]:
    return sessionmaker(bind=engine, expire_on_commit=False)


def ping_database(engine: Engine) -> bool:
    """Return True if the database answers `SELECT 1`; log a warning and return False if not."""
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
    except SQLAlchemyError as exc:
        logger.warning("database ping failed", extra={"error": type(exc).__name__})
        return False
    return True
