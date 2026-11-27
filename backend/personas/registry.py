"""Immutable, id-keyed collection of validated programming personas."""

from collections.abc import Iterable, Mapping
from types import MappingProxyType

from backend.personas.errors import DuplicatePersonaError, UnknownPersonaError
from backend.personas.schema import ProgrammingPersona


class PersonaRegistry:
    def __init__(self, personas: Iterable[ProgrammingPersona]) -> None:
        by_id: dict[str, ProgrammingPersona] = {}
        for persona in personas:
            if persona.id in by_id:
                raise DuplicatePersonaError(persona.id)
            by_id[persona.id] = persona
        self._personas: Mapping[str, ProgrammingPersona] = MappingProxyType(
            dict(sorted(by_id.items()))
        )

    @property
    def ids(self) -> list[str]:
        return list(self._personas)

    def get(self, persona_id: str) -> ProgrammingPersona:
        try:
            return self._personas[persona_id]
        except KeyError:
            raise UnknownPersonaError(persona_id, self.ids) from None

    def all(self) -> list[ProgrammingPersona]:
        return list(self._personas.values())

    def __len__(self) -> int:
        return len(self._personas)
