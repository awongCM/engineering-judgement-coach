"""Builders for synthetic persona test data."""

from pathlib import Path
from typing import Any

import yaml

from backend.personas.schema import ProgrammingPersona

KNOWLEDGE_AREAS = (
    "fundamentals",
    "runtime_model",
    "memory_management",
    "concurrency_model",
    "ecosystem",
    "package_management",
    "testing",
    "debugging",
)


def _knowledge_area() -> dict[str, Any]:
    return {
        "summary": "Synthetic summary.",
        "key_concepts": ["A key concept"],
        "tools": ["a-tool"],
    }


def make_persona_data(persona_id: str = "java", version: str = "1.0.0") -> dict[str, Any]:
    data: dict[str, Any] = {
        "schema_version": 1,
        "id": persona_id,
        "version": version,
        "display_name": f"{persona_id.title()} persona",
        "language": persona_id.title(),
        "runtime": "Synthetic runtime",
        "primary_framework": "Synthetic framework",
        "summary": "Synthetic persona used in tests.",
        "idioms": [{"name": "An idiom", "description": "Why it matters."}],
        "exercises": [
            {
                "id": f"{persona_id}-ex-001",
                "title": "An exercise",
                "topic": "testing_strategies",
                "learning_mode": "practice",
                "difficulty": "beginner",
                "prompt": "Do the thing and explain why.",
            }
        ],
        "assessment_criteria": [
            {
                "id": f"{persona_id}-ac-001",
                "scope": "shared",
                "description": "Can explain the thing.",
            }
        ],
    }
    data.update({area: _knowledge_area() for area in KNOWLEDGE_AREAS})
    return data


def make_persona(persona_id: str = "java", version: str = "1.0.0") -> ProgrammingPersona:
    return ProgrammingPersona.model_validate(make_persona_data(persona_id, version))


def write_persona(root: Path, folder: str, data: dict[str, Any]) -> Path:
    path = root / folder / "persona.yaml"
    path.parent.mkdir(parents=True)
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    return path
