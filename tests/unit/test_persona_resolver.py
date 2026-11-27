import pytest

from backend.personas.errors import UnknownPersonaError
from backend.personas.registry import PersonaRegistry
from backend.personas.resolver import PersonaResolver
from tests.persona_factory import make_persona


@pytest.fixture
def registry() -> PersonaRegistry:
    return PersonaRegistry([make_persona("java"), make_persona("python")])


@pytest.fixture
def resolver(registry: PersonaRegistry) -> PersonaResolver:
    return PersonaResolver(registry, default_persona_id="python")


@pytest.mark.parametrize("persona_id", ["java", "python"])
def test_resolves_explicit_persona(resolver: PersonaResolver, persona_id: str) -> None:
    assert resolver.resolve(persona_id).id == persona_id


def test_falls_back_to_default_when_no_persona_requested(resolver: PersonaResolver) -> None:
    assert resolver.default_persona_id == "python"
    assert resolver.resolve().id == "python"
    assert resolver.resolve(None).id == "python"


def test_switching_personas_is_stateless(
    resolver: PersonaResolver, registry: PersonaRegistry
) -> None:
    sequence = ["java", "python", "java"]

    resolved = [resolver.resolve(persona_id) for persona_id in sequence]

    assert [persona.id for persona in resolved] == sequence
    assert resolved[0] is resolved[2]
    assert resolver.resolve().id == "python"
    assert registry.ids == ["java", "python"]


def test_unknown_persona_is_rejected(resolver: PersonaResolver) -> None:
    with pytest.raises(UnknownPersonaError, match="Unknown persona 'go'"):
        resolver.resolve("go")


def test_unregistered_default_is_rejected_at_construction(registry: PersonaRegistry) -> None:
    with pytest.raises(UnknownPersonaError, match="Unknown persona 'rust'"):
        PersonaResolver(registry, default_persona_id="rust")


def test_available_lists_summaries_sorted_by_id(resolver: PersonaResolver) -> None:
    summaries = resolver.available()

    assert [summary.id for summary in summaries] == ["java", "python"]
    assert summaries[0].version == "1.0.0"
