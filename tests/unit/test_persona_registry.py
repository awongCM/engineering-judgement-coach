import pytest

from backend.personas.errors import DuplicatePersonaError, UnknownPersonaError
from backend.personas.registry import PersonaRegistry
from tests.persona_factory import make_persona


def test_registers_personas_sorted_by_id() -> None:
    registry = PersonaRegistry([make_persona("python"), make_persona("java")])

    assert len(registry) == 2
    assert registry.ids == ["java", "python"]
    assert [persona.id for persona in registry.all()] == ["java", "python"]


def test_get_returns_registered_persona() -> None:
    java = make_persona("java")
    registry = PersonaRegistry([java, make_persona("python")])

    assert registry.get("java") is java


def test_rejects_duplicate_ids() -> None:
    with pytest.raises(DuplicatePersonaError, match="Duplicate persona id 'java'"):
        PersonaRegistry([make_persona("java", "1.0.0"), make_persona("java", "2.0.0")])


def test_unknown_id_reports_available_personas() -> None:
    registry = PersonaRegistry([make_persona("java"), make_persona("python")])

    with pytest.raises(UnknownPersonaError) as exc_info:
        registry.get("go")

    assert str(exc_info.value) == "Unknown persona 'go'. Available: java, python"
    assert exc_info.value.persona_id == "go"
    assert exc_info.value.available == ("java", "python")


def test_returned_lists_do_not_mutate_registry() -> None:
    registry = PersonaRegistry([make_persona("java"), make_persona("python")])

    registry.all().clear()
    registry.ids.clear()

    assert len(registry) == 2
    assert registry.ids == ["java", "python"]
