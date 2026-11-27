"""FastAPI dependencies that expose application-scoped services from `app.state`."""

from collections.abc import Callable

from fastapi import Request
from sqlalchemy import Engine

from backend.persistence.database import ping_database
from backend.personas.resolver import PersonaResolver

DatabasePing = Callable[[], bool]


def get_persona_resolver(request: Request) -> PersonaResolver:
    resolver: PersonaResolver = request.app.state.persona_resolver
    return resolver


def get_db_ping(request: Request) -> DatabasePing:
    engine: Engine = request.app.state.db_engine
    return lambda: ping_database(engine)
