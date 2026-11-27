from pathlib import Path

import pytest

from backend.personas.errors import PersonaConfigError
from backend.personas.loader import load_personas
from tests.persona_factory import make_persona_data, write_persona


def test_loads_all_personas_sorted_by_folder(tmp_path: Path) -> None:
    write_persona(tmp_path, "python", make_persona_data("python"))
    write_persona(tmp_path, "java", make_persona_data("java"))

    personas = load_personas(tmp_path)

    assert [persona.id for persona in personas] == ["java", "python"]


def test_ignores_files_outside_persona_folders(tmp_path: Path) -> None:
    write_persona(tmp_path, "java", make_persona_data("java"))
    (tmp_path / "persona.yaml").write_text("not: loaded\n", encoding="utf-8")
    (tmp_path / "notes").mkdir()
    (tmp_path / "notes" / "readme.md").write_text("ignored\n", encoding="utf-8")

    assert [persona.id for persona in load_personas(tmp_path)] == ["java"]


def test_rejects_id_that_does_not_match_folder(tmp_path: Path) -> None:
    path = write_persona(tmp_path, "jvm", make_persona_data("java"))

    with pytest.raises(PersonaConfigError, match="must match its folder name 'jvm'") as exc_info:
        load_personas(tmp_path)

    assert exc_info.value.path == path


def test_rejects_malformed_yaml(tmp_path: Path) -> None:
    path = tmp_path / "java" / "persona.yaml"
    path.parent.mkdir()
    path.write_text("id: [unclosed\n", encoding="utf-8")

    with pytest.raises(PersonaConfigError, match="cannot read YAML") as exc_info:
        load_personas(tmp_path)

    assert str(path) in str(exc_info.value)


def test_rejects_non_mapping_yaml(tmp_path: Path) -> None:
    path = tmp_path / "java" / "persona.yaml"
    path.parent.mkdir()
    path.write_text("- just\n- a list\n", encoding="utf-8")

    with pytest.raises(PersonaConfigError, match="must be a mapping"):
        load_personas(tmp_path)


def test_rejects_schema_violation_and_names_the_field(tmp_path: Path) -> None:
    data = make_persona_data("java")
    del data["testing"]
    path = write_persona(tmp_path, "java", data)

    with pytest.raises(PersonaConfigError, match="invalid persona definition") as exc_info:
        load_personas(tmp_path)

    message = str(exc_info.value)
    assert str(path) in message
    assert "testing" in message


def test_rejects_directory_without_persona_files(tmp_path: Path) -> None:
    with pytest.raises(PersonaConfigError, match=r"no \*/persona\.yaml files found"):
        load_personas(tmp_path)


def test_rejects_missing_directory(tmp_path: Path) -> None:
    with pytest.raises(PersonaConfigError, match="does not exist"):
        load_personas(tmp_path / "missing")
