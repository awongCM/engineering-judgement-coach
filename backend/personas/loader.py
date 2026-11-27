"""Discovers persona definition files and validates them into ProgrammingPersona models."""

from pathlib import Path

import yaml
from pydantic import ValidationError

from backend.personas.errors import PersonaConfigError
from backend.personas.schema import ProgrammingPersona

PERSONA_FILENAME = "persona.yaml"


def load_personas(directory: Path) -> list[ProgrammingPersona]:
    if not directory.is_dir():
        raise PersonaConfigError(directory, "persona directory does not exist")
    files = sorted(directory.glob(f"*/{PERSONA_FILENAME}"))
    if not files:
        raise PersonaConfigError(directory, f"no */{PERSONA_FILENAME} files found")
    return [load_persona_file(path) for path in files]


def load_persona_file(path: Path) -> ProgrammingPersona:
    try:
        raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as exc:
        raise PersonaConfigError(path, f"cannot read YAML: {exc}") from exc
    if not isinstance(raw, dict):
        raise PersonaConfigError(path, "top-level YAML value must be a mapping")
    try:
        persona = ProgrammingPersona.model_validate(raw)
    except ValidationError as exc:
        raise PersonaConfigError(path, f"invalid persona definition:\n{exc}") from exc
    folder = path.parent.name
    if persona.id != folder:
        raise PersonaConfigError(
            path, f"persona id '{persona.id}' must match its folder name '{folder}'"
        )
    return persona
