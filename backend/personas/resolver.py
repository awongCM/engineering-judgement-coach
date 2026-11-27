"""Selects the programming persona for a request or workflow."""

from backend.personas.registry import PersonaRegistry
from backend.personas.schema import PersonaSummary, ProgrammingPersona


class PersonaResolver:
    """Resolves the explicitly requested persona, falling back to the configured default.

    Resolution is stateless: switching personas never mutates shared state, so learning
    history keyed by engineer survives persona switches.
    """

    def __init__(self, registry: PersonaRegistry, default_persona_id: str) -> None:
        self._registry = registry
        self._default = registry.get(default_persona_id)

    @property
    def default_persona_id(self) -> str:
        return self._default.id

    def resolve(self, persona_id: str | None = None) -> ProgrammingPersona:
        if persona_id is None:
            return self._default
        return self._registry.get(persona_id)

    def available(self) -> list[PersonaSummary]:
        return [PersonaSummary.from_persona(persona) for persona in self._registry.all()]
