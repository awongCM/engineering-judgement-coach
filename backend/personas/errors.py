"""Errors raised while loading, registering or resolving programming personas."""

from collections.abc import Sequence
from pathlib import Path


class PersonaError(Exception):
    """Base class for persona configuration and resolution errors."""


class PersonaConfigError(PersonaError):
    """A persona directory or definition file is missing or invalid."""

    def __init__(self, path: Path, reason: str) -> None:
        self.path = path
        self.reason = reason
        super().__init__(f"{path}: {reason}")


class DuplicatePersonaError(PersonaError):
    """Two persona definitions declare the same id."""

    def __init__(self, persona_id: str) -> None:
        self.persona_id = persona_id
        super().__init__(f"Duplicate persona id '{persona_id}'")


class UnknownPersonaError(PersonaError):
    """The requested persona id is not registered."""

    def __init__(self, persona_id: str, available: Sequence[str]) -> None:
        self.persona_id = persona_id
        self.available = tuple(available)
        super().__init__(f"Unknown persona '{persona_id}'. Available: {', '.join(self.available)}")
