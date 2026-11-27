"""Errors raised while loading, registering or resolving programming personas."""

from pathlib import Path


class PersonaError(Exception):
    """Base class for persona configuration and resolution errors."""


class PersonaConfigError(PersonaError):
    """A persona directory or definition file is missing or invalid."""

    def __init__(self, path: Path, reason: str) -> None:
        self.path = path
        self.reason = reason
        super().__init__(f"{path}: {reason}")
