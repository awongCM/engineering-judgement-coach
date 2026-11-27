from typing import Annotated, Literal

from fastapi import APIRouter, Depends, Response, status
from pydantic import BaseModel

from backend import __version__
from backend.api.dependencies import DatabasePing, get_db_ping, get_persona_resolver
from backend.personas.resolver import PersonaResolver

router = APIRouter(tags=["health"])


class HealthResponse(BaseModel):
    status: Literal["ok", "degraded"]
    version: str
    database: Literal["ok", "unavailable"]
    personas_loaded: int


@router.get("/health", responses={503: {"model": HealthResponse}})
def health(
    response: Response,
    resolver: Annotated[PersonaResolver, Depends(get_persona_resolver)],
    db_ping: Annotated[DatabasePing, Depends(get_db_ping)],
) -> HealthResponse:
    database_ok = db_ping()
    if not database_ok:
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    return HealthResponse(
        status="ok" if database_ok else "degraded",
        version=__version__,
        database="ok" if database_ok else "unavailable",
        personas_loaded=len(resolver.available()),
    )
