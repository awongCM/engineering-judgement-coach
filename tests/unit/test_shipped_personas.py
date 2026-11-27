from pathlib import Path

import pytest

from backend.personas.loader import load_personas
from backend.personas.schema import CompetencyScope, ProgrammingPersona

SHIPPED_PERSONAS_DIR = Path(__file__).resolve().parents[2] / "personas"


@pytest.fixture(scope="module")
def shipped() -> dict[str, ProgrammingPersona]:
    return {persona.id: persona for persona in load_personas(SHIPPED_PERSONAS_DIR)}


def test_shipped_personas_include_java_and_python(shipped: dict[str, ProgrammingPersona]) -> None:
    assert {"java", "python"} <= shipped.keys()


@pytest.mark.parametrize("persona_id", ["java", "python"])
def test_starter_persona_meets_content_counts(
    shipped: dict[str, ProgrammingPersona], persona_id: str
) -> None:
    persona = shipped[persona_id]

    assert persona.version == "1.0.0"
    assert len(persona.exercises) == 3
    assert len({exercise.topic for exercise in persona.exercises}) == 3
    assert len({exercise.learning_mode for exercise in persona.exercises}) >= 2
    assert len(persona.assessment_criteria) == 5
    assert {criterion.scope for criterion in persona.assessment_criteria} == set(CompetencyScope)
