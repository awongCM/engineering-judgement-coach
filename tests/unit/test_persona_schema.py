from typing import Any

import pytest
from pydantic import ValidationError

from backend.personas.schema import CompetencyScope, PersonaSummary, ProgrammingPersona
from tests.persona_factory import KNOWLEDGE_AREAS, make_persona, make_persona_data


def _assert_invalid(data: dict[str, Any], match: str | None = None) -> None:
    with pytest.raises(ValidationError, match=match):
        ProgrammingPersona.model_validate(data)


def test_valid_persona_parses() -> None:
    persona = ProgrammingPersona.model_validate(make_persona_data())

    assert persona.id == "java"
    assert persona.ref == "java@1.0.0"
    assert persona.assessment_criteria[0].scope is CompetencyScope.SHARED
    assert persona.runtime_model.key_concepts == ("A key concept",)


@pytest.mark.parametrize("area", KNOWLEDGE_AREAS)
def test_missing_knowledge_area_is_rejected(area: str) -> None:
    data = make_persona_data()
    del data[area]
    _assert_invalid(data, match=area)


def test_unknown_top_level_key_is_rejected() -> None:
    data = make_persona_data()
    data["favourite_colour"] = "blue"
    _assert_invalid(data, match="favourite_colour")


def test_unknown_nested_key_is_rejected() -> None:
    data = make_persona_data()
    data["runtime_model"]["surprise"] = "x"
    _assert_invalid(data, match="surprise")


@pytest.mark.parametrize("version", ["1.0", "v1.0.0", "1.0.0-beta", "01.0.0", ""])
def test_invalid_semver_is_rejected(version: str) -> None:
    data = make_persona_data()
    data["version"] = version
    _assert_invalid(data)


@pytest.mark.parametrize("persona_id", ["Java", "1java", "java_ee", "", "java!"])
def test_invalid_persona_id_is_rejected(persona_id: str) -> None:
    data = make_persona_data()
    data["id"] = persona_id
    _assert_invalid(data)


@pytest.mark.parametrize(
    ("field", "value"),
    [("topic", "quantum_computing"), ("learning_mode", "daydream"), ("difficulty", "expert")],
)
def test_unknown_exercise_vocabulary_is_rejected(field: str, value: str) -> None:
    data = make_persona_data()
    data["exercises"][0][field] = value
    _assert_invalid(data)


def test_unknown_competency_scope_is_rejected() -> None:
    data = make_persona_data()
    data["assessment_criteria"][0]["scope"] = "organisational"
    _assert_invalid(data)


def test_duplicate_exercise_ids_are_rejected() -> None:
    data = make_persona_data()
    data["exercises"].append(dict(data["exercises"][0]))
    _assert_invalid(data, match="duplicate exercise ids: java-ex-001")


def test_duplicate_assessment_criterion_ids_are_rejected() -> None:
    data = make_persona_data()
    data["assessment_criteria"].append(dict(data["assessment_criteria"][0]))
    _assert_invalid(data, match="duplicate assessment criterion ids: java-ac-001")


def test_unsupported_schema_version_is_rejected() -> None:
    data = make_persona_data()
    data["schema_version"] = 2
    _assert_invalid(data, match="schema_version")


def test_empty_key_concepts_are_rejected() -> None:
    data = make_persona_data()
    data["memory_management"]["key_concepts"] = []
    _assert_invalid(data, match="key_concepts")


def test_blank_summary_is_rejected() -> None:
    data = make_persona_data()
    data["summary"] = "   "
    _assert_invalid(data, match="summary")


@pytest.mark.parametrize("collection", ["idioms", "exercises", "assessment_criteria"])
def test_empty_collections_are_rejected(collection: str) -> None:
    data = make_persona_data()
    data[collection] = []
    _assert_invalid(data, match=collection)


def test_persona_is_immutable() -> None:
    persona = make_persona()
    with pytest.raises(ValidationError):
        persona.version = "2.0.0"  # type: ignore[misc]


def test_summary_is_built_from_persona() -> None:
    persona = make_persona("python", "1.2.3")

    summary = PersonaSummary.from_persona(persona)

    assert summary.model_dump() == {
        "id": "python",
        "version": "1.2.3",
        "display_name": "Python persona",
        "language": "Python",
        "runtime": "Synthetic runtime",
        "primary_framework": "Synthetic framework",
        "summary": "Synthetic persona used in tests.",
    }
