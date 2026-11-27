"""Application factory: wires configuration, personas, LLM provider and database."""

import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from backend import __version__
from backend.api import health, personas
from backend.config import Settings
from backend.logging_config import configure_logging
from backend.persistence.database import create_db_engine, create_session_factory
from backend.personas.errors import PersonaError, UnknownPersonaError
from backend.personas.loader import load_personas
from backend.personas.registry import PersonaRegistry
from backend.personas.resolver import PersonaResolver
from backend.providers.base import LLMProviderError
from backend.providers.factory import create_llm_provider

logger = logging.getLogger(__name__)


def create_app(settings: Settings | None = None) -> FastAPI:
    app_settings = settings or Settings()
    configure_logging(app_settings.log_level)

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        try:
            loaded = load_personas(app_settings.personas_dir)
            resolver = PersonaResolver(PersonaRegistry(loaded), app_settings.default_persona_id)
            llm_provider = create_llm_provider(app_settings)
        except (PersonaError, LLMProviderError) as exc:
            logger.error("startup failed: %s", exc)
            raise
        logger.info(
            "personas loaded",
            extra={
                "personas": ",".join(persona.ref for persona in loaded),
                "default_persona": resolver.default_persona_id,
            },
        )
        logger.info(
            "llm provider selected",
            extra={"provider": llm_provider.name, "model": app_settings.llm_model},
        )

        engine = create_db_engine(app_settings.database_url, app_settings.db_health_timeout_seconds)
        app.state.settings = app_settings
        app.state.persona_resolver = resolver
        app.state.llm_provider = llm_provider
        app.state.db_engine = engine
        app.state.db_session_factory = create_session_factory(engine)
        try:
            yield
        finally:
            engine.dispose()

    app = FastAPI(title="AI Engineering Twin", version=__version__, lifespan=lifespan)
    app.include_router(health.router)
    app.include_router(personas.router)

    @app.exception_handler(UnknownPersonaError)
    async def handle_unknown_persona(request: Request, exc: UnknownPersonaError) -> JSONResponse:
        return JSONResponse(status_code=status.HTTP_404_NOT_FOUND, content={"detail": str(exc)})

    return app


app = create_app()
