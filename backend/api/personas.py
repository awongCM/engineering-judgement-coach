from typing import Annotated

from fastapi import APIRouter, Depends, Path

from backend.api.dependencies import get_persona_resolver
from backend.personas.resolver import PersonaResolver
from backend.personas.schema import SLUG_PATTERN, PersonaSummary, ProgrammingPersona

router = APIRouter(prefix="/personas", tags=["personas"])

Resolver = Annotated[PersonaResolver, Depends(get_persona_resolver)]
PersonaId = Annotated[str, Path(pattern=SLUG_PATTERN, max_length=64)]


@router.get("")
def list_personas(resolver: Resolver) -> list[PersonaSummary]:
    return resolver.available()


@router.get("/{persona_id}", responses={404: {"description": "Unknown persona"}})
def get_persona(persona_id: PersonaId, resolver: Resolver) -> ProgrammingPersona:
    return resolver.resolve(persona_id)
