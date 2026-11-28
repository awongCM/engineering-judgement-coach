# Milestone 1 — Foundation Implementation Plan

> **SUPERSEDED (2026-11-28):** Do not execute this plan. The active product slice is
> the embedded Engineering Judgement Coach skill
> (`.agents/skills/engineering-judgement-coach/`). See
> `docs/superpowers/specs/2026-11-28-embedded-engineering-twin-design.md`.

> **For agentic workers (historical):** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A runnable FastAPI modular-monolith foundation that loads, validates, registers and resolves the Java and Python programming personas, exposes `/health` and `/personas` endpoints, and defines a provider-neutral LLM interface with a deterministic fake.

**Architecture:** Persona definitions are YAML data files under `personas/<id>/persona.yaml`, discovered at startup, validated by frozen Pydantic models and held in an immutable `PersonaRegistry`. A stateless `PersonaResolver` (explicit id, else configured default) is the only persona entry point for the API and future workflows. Settings come from environment variables; Postgres runs in Docker Compose and is only pinged in this milestone.

**Tech Stack:** Python ≥3.11, uv, FastAPI, Pydantic v2, pydantic-settings, SQLAlchemy 2, psycopg 3, PyYAML, pytest, httpx, ruff, mypy, Docker Compose (`postgres:16`).

**Spec:** `docs/superpowers/specs/2026-11-27-milestone-1-foundation-design.md`

## Global Constraints

- `requires-python = ">=3.11"`; ruff `target-version = "py311"`; mypy `strict = true` on `backend/`.
- Runtime dependencies are exactly: `fastapi`, `uvicorn[standard]`, `pydantic`, `pydantic-settings`, `sqlalchemy`, `psycopg[binary]`, `pyyaml`. Dev: `pytest`, `httpx`, `ruff`, `mypy`, `types-PyYAML`. Add nothing else.
- No real LLM adapters, no Alembic, no tables, no frontend, no learning/mentoring/governance modules.
- All Pydantic persona and provider models: `frozen=True`, `extra="forbid"`.
- Persona id pattern `^[a-z][a-z0-9-]*$`; version pattern semver `MAJOR.MINOR.PATCH`; `schema_version: Literal[1]`.
- Application version `0.1.0` lives in `backend.__version__` and `pyproject.toml`.
- Default persona `python`; default LLM provider `fake`; default model `fake-model`.
- The test suite must not require a running Postgres.
- This machine has standalone `docker-compose` (v2.26) via Colima, not the `docker compose` plugin. Use `docker-compose` in commands.
- Synthetic content only. No secrets in source control; `.env` is git-ignored.
- Before every commit: `uv run ruff check --fix . && uv run ruff format . && uv run mypy backend && uv run pytest`.

## File Map

| File | Responsibility | Task |
|------|----------------|------|
| `pyproject.toml`, `uv.lock`, `.gitignore` | Project metadata, deps, tool config | 1 |
| `backend/__init__.py` | Package marker, `__version__` | 1 |
| `tests/__init__.py`, `tests/unit/__init__.py` | Test packages (unique module names across dirs) | 1 |
| `backend/models/learning.py` | `CurriculumTopic`, `LearningMode`, `Difficulty` enums | 2 |
| `backend/personas/schema.py` | Persona Pydantic models, `PersonaSummary` | 2 |
| `tests/persona_factory.py` | Synthetic persona data builders | 2 |
| `backend/personas/errors.py` | Persona exception hierarchy | 3, 4 |
| `backend/personas/loader.py` | YAML discovery and validation | 3 |
| `backend/personas/registry.py` | Immutable id → persona store | 4 |
| `backend/personas/resolver.py` | Explicit-or-default persona selection | 5 |
| `personas/java/persona.yaml`, `personas/python/persona.yaml` | Starter persona content | 6 |
| `backend/config.py` | `Settings` | 7 |
| `backend/logging_config.py` | Key=value log formatter, `configure_logging` | 7 |
| `.env.example` | Documented env vars | 7, 9 |
| `backend/providers/{base,fake,factory}.py` | LLM interface, fake, factory | 8 |
| `backend/persistence/database.py` | Engine, session factory, ping | 9 |
| `docker-compose.yml` | Local Postgres | 9 |
| `backend/api/{dependencies,health,personas}.py` | HTTP layer | 10 |
| `backend/main.py` | App factory + lifespan | 10 |
| `README.md`, `docs/ARCHITECTURE.md`, `docs/PERSONA_ARCHITECTURE.md` | Documentation | 11 |

---

### Task 1: Project scaffold and tooling

**Files:**
- Create: `pyproject.toml`, `.gitignore`, `backend/__init__.py`, `tests/__init__.py`, `tests/unit/__init__.py`
- Test: `tests/unit/test_version.py`
- Generated: `uv.lock`

**Interfaces:**
- Produces: importable package `backend` with `backend.__version__: str == "0.1.0"`; working `uv run pytest`, `uv run ruff`, `uv run mypy`.

- [ ] **Step 1: Write `pyproject.toml`**

```toml
[project]
name = "engineering-judgement-coach"
version = "0.1.0"
description = "Engineering Judgement Coach: model-neutral engineering learning and mentoring PoC"
requires-python = ">=3.11"
dependencies = [
    "fastapi>=0.115",
    "uvicorn[standard]>=0.30",
    "pydantic>=2.7",
    "pydantic-settings>=2.3",
    "sqlalchemy>=2.0",
    "psycopg[binary]>=3.2",
    "pyyaml>=6.0",
]

[dependency-groups]
dev = [
    "pytest>=8.0",
    "httpx>=0.27",
    "ruff>=0.6",
    "mypy>=1.10",
    "types-PyYAML>=6.0",
]

[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["."]
addopts = "-ra"

[tool.ruff]
line-length = 100
target-version = "py311"

[tool.ruff.lint]
select = ["E", "F", "I", "B", "UP", "SIM"]

[tool.mypy]
python_version = "3.11"
strict = true
plugins = ["pydantic.mypy"]
```

There is deliberately no `[build-system]`: uv treats the project as an application and does not install it; `pythonpath = ["."]` (pytest) and uvicorn's default `--app-dir .` make `backend` importable from the repo root.

- [ ] **Step 2: Write `.gitignore`**

```gitignore
.venv/
__pycache__/
*.py[cod]
.pytest_cache/
.mypy_cache/
.ruff_cache/
.env
.DS_Store
```

- [ ] **Step 3: Install dependencies**

Run: `uv sync`
Expected: creates `.venv/` and `uv.lock`, ends with `Installed N packages`.

- [ ] **Step 4: Write the failing test**

Create empty `tests/__init__.py` and `tests/unit/__init__.py`, then `tests/unit/test_version.py`:

```python
import tomllib
from pathlib import Path

import backend


def test_package_version_matches_pyproject() -> None:
    pyproject_path = Path(__file__).resolve().parents[2] / "pyproject.toml"
    pyproject = tomllib.loads(pyproject_path.read_text(encoding="utf-8"))

    assert backend.__version__ == pyproject["project"]["version"]
```

- [ ] **Step 5: Run test to verify it fails**

Run: `uv run pytest tests/unit/test_version.py -v`
Expected: FAIL — `ModuleNotFoundError: No module named 'backend'`

- [ ] **Step 6: Write minimal implementation**

`backend/__init__.py`:

```python
"""Engineering Judgement Coach backend package."""

__version__ = "0.1.0"
```

- [ ] **Step 7: Run all checks**

Run: `uv run pytest -v && uv run ruff check . && uv run ruff format --check . && uv run mypy backend`
Expected: 1 passed; ruff `All checks passed!`; mypy `Success: no issues found in 1 source file`.

- [ ] **Step 8: Commit**

```bash
git add pyproject.toml uv.lock .gitignore backend/__init__.py tests/__init__.py tests/unit/__init__.py tests/unit/test_version.py
git commit -m "chore: scaffold Python project with uv, pytest, ruff and mypy"
```

---

### Task 2: Learning vocabulary and persona schema

**Files:**
- Create: `backend/models/__init__.py` (empty), `backend/models/learning.py`, `backend/personas/__init__.py` (empty), `backend/personas/schema.py`, `tests/persona_factory.py`
- Test: `tests/unit/test_persona_schema.py`

**Interfaces:**
- Produces:
  - `backend.models.learning`: `CurriculumTopic`, `LearningMode`, `Difficulty` (`StrEnum`).
  - `backend.personas.schema`: `SLUG_PATTERN: str`, `SEMVER_PATTERN: str`, `KnowledgeArea`, `Idiom`, `ExerciseSeed`, `CompetencyScope` (`StrEnum`: `shared|language|runtime`), `AssessmentCriterion`, `ProgrammingPersona` (with property `ref -> str` returning `"<id>@<version>"`), `PersonaSummary` (with `classmethod from_persona(persona) -> PersonaSummary`).
  - `tests.persona_factory`: `KNOWLEDGE_AREAS: tuple[str, ...]`, `make_persona_data(persona_id: str = "java", version: str = "1.0.0") -> dict[str, Any]`, `make_persona(persona_id: str = "java", version: str = "1.0.0") -> ProgrammingPersona`, `write_persona(root: Path, folder: str, data: dict[str, Any]) -> Path`.

- [ ] **Step 1: Write the test data factory**

`tests/persona_factory.py`:

```python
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
```

- [ ] **Step 2: Write the failing tests**

`tests/unit/test_persona_schema.py`:

```python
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
```

- [ ] **Step 3: Run tests to verify they fail**

Run: `uv run pytest tests/unit/test_persona_schema.py -v`
Expected: FAIL at collection — `ModuleNotFoundError: No module named 'backend.personas'`

- [ ] **Step 4: Write `backend/models/learning.py`**

```python
"""Shared learning vocabulary used by personas and, later, the curriculum."""

from enum import StrEnum


class CurriculumTopic(StrEnum):
    PROGRAMMING_FUNDAMENTALS = "programming_fundamentals"
    DATA_STRUCTURES_AND_ALGORITHMS = "data_structures_and_algorithms"
    OOP_AND_FUNCTIONAL_PROGRAMMING = "oop_and_functional_programming"
    SOFTWARE_DESIGN_PRINCIPLES = "software_design_principles"
    CLEAN_CODE_AND_MAINTAINABILITY = "clean_code_and_maintainability"
    TESTING_STRATEGIES = "testing_strategies"
    DEBUGGING_AND_TROUBLESHOOTING = "debugging_and_troubleshooting"
    DATABASE_FUNDAMENTALS = "database_fundamentals"
    API_DESIGN = "api_design"
    SYSTEM_DESIGN = "system_design"
    DISTRIBUTED_SYSTEMS = "distributed_systems"
    SECURITY_FUNDAMENTALS = "security_fundamentals"
    PERFORMANCE_AND_RELIABILITY = "performance_and_reliability"
    ENGINEERING_JUDGEMENT = "engineering_judgement"
    AGENTIC_ENGINEERING_PRACTICES = "agentic_engineering_practices"


class LearningMode(StrEnum):
    LEARN = "learn"
    PRACTICE = "practice"
    REVERSE_ENGINEER = "reverse_engineer"
    CHALLENGE = "challenge"
    COMPARE = "compare"
    REFLECT = "reflect"
    AGENT_ORCHESTRATION = "agent_orchestration"


class Difficulty(StrEnum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"
```

- [ ] **Step 5: Write `backend/personas/schema.py`**

```python
"""Versioned programming persona definitions, validated on load."""

from enum import StrEnum
from typing import Annotated, Literal, Self

from pydantic import BaseModel, ConfigDict, Field, StringConstraints, model_validator

from backend.models.learning import CurriculumTopic, Difficulty, LearningMode

SLUG_PATTERN = r"^[a-z][a-z0-9-]*$"
SEMVER_PATTERN = r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$"

NonEmptyStr = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
Slug = Annotated[str, StringConstraints(pattern=SLUG_PATTERN)]
SemVer = Annotated[str, StringConstraints(pattern=SEMVER_PATTERN)]


class _PersonaModel(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")


class KnowledgeArea(_PersonaModel):
    summary: NonEmptyStr
    key_concepts: tuple[NonEmptyStr, ...] = Field(min_length=1)
    tools: tuple[NonEmptyStr, ...] = ()


class Idiom(_PersonaModel):
    name: NonEmptyStr
    description: NonEmptyStr


class ExerciseSeed(_PersonaModel):
    id: Slug
    title: NonEmptyStr
    topic: CurriculumTopic
    learning_mode: LearningMode
    difficulty: Difficulty
    prompt: NonEmptyStr


class CompetencyScope(StrEnum):
    SHARED = "shared"
    LANGUAGE = "language"
    RUNTIME = "runtime"


class AssessmentCriterion(_PersonaModel):
    id: Slug
    scope: CompetencyScope
    description: NonEmptyStr


class ProgrammingPersona(_PersonaModel):
    schema_version: Literal[1]
    id: Slug
    version: SemVer
    display_name: NonEmptyStr
    language: NonEmptyStr
    runtime: NonEmptyStr
    primary_framework: NonEmptyStr
    summary: NonEmptyStr

    fundamentals: KnowledgeArea
    runtime_model: KnowledgeArea
    memory_management: KnowledgeArea
    concurrency_model: KnowledgeArea
    ecosystem: KnowledgeArea
    package_management: KnowledgeArea
    testing: KnowledgeArea
    debugging: KnowledgeArea

    idioms: tuple[Idiom, ...] = Field(min_length=1)
    exercises: tuple[ExerciseSeed, ...] = Field(min_length=1)
    assessment_criteria: tuple[AssessmentCriterion, ...] = Field(min_length=1)

    @model_validator(mode="after")
    def check_unique_ids(self) -> Self:
        _ensure_unique("exercise", [exercise.id for exercise in self.exercises])
        _ensure_unique(
            "assessment criterion", [criterion.id for criterion in self.assessment_criteria]
        )
        return self

    @property
    def ref(self) -> str:
        return f"{self.id}@{self.version}"


class PersonaSummary(_PersonaModel):
    id: str
    version: str
    display_name: str
    language: str
    runtime: str
    primary_framework: str
    summary: str

    @classmethod
    def from_persona(cls, persona: ProgrammingPersona) -> "PersonaSummary":
        return cls(
            id=persona.id,
            version=persona.version,
            display_name=persona.display_name,
            language=persona.language,
            runtime=persona.runtime,
            primary_framework=persona.primary_framework,
            summary=persona.summary,
        )


def _ensure_unique(kind: str, ids: list[str]) -> None:
    duplicates = sorted({item for item in ids if ids.count(item) > 1})
    if duplicates:
        raise ValueError(f"duplicate {kind} ids: {', '.join(duplicates)}")
```

- [ ] **Step 6: Run tests to verify they pass**

Run: `uv run pytest tests/unit/test_persona_schema.py -v`
Expected: all PASS.

- [ ] **Step 7: Run all checks and commit**

```bash
uv run ruff check --fix . && uv run ruff format . && uv run mypy backend && uv run pytest
git add backend/models backend/personas/__init__.py backend/personas/schema.py tests/persona_factory.py tests/unit/test_persona_schema.py
git commit -m "feat(personas): add versioned persona schema and shared learning vocabulary"
```

---

### Task 3: Persona loader

**Files:**
- Create: `backend/personas/errors.py`, `backend/personas/loader.py`
- Test: `tests/unit/test_persona_loader.py`

**Interfaces:**
- Consumes: `ProgrammingPersona` (Task 2); `make_persona_data`, `write_persona` (Task 2).
- Produces:
  - `backend.personas.errors`: `PersonaError(Exception)`; `PersonaConfigError(PersonaError)` with `__init__(self, path: Path, reason: str)`, attributes `path`, `reason`, message `"{path}: {reason}"`.
  - `backend.personas.loader`: `PERSONA_FILENAME = "persona.yaml"`, `load_personas(directory: Path) -> list[ProgrammingPersona]`, `load_persona_file(path: Path) -> ProgrammingPersona`.

- [ ] **Step 1: Write the failing tests**

`tests/unit/test_persona_loader.py`:

```python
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
```

- [ ] **Step 2: Run tests to verify they fail**

Run: `uv run pytest tests/unit/test_persona_loader.py -v`
Expected: FAIL at collection — `ModuleNotFoundError: No module named 'backend.personas.errors'`

- [ ] **Step 3: Write `backend/personas/errors.py`**

```python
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
```

- [ ] **Step 4: Write `backend/personas/loader.py`**

```python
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
```

- [ ] **Step 5: Run tests to verify they pass**

Run: `uv run pytest tests/unit/test_persona_loader.py -v`
Expected: all PASS.

- [ ] **Step 6: Run all checks and commit**

```bash
uv run ruff check --fix . && uv run ruff format . && uv run mypy backend && uv run pytest
git add backend/personas/errors.py backend/personas/loader.py tests/unit/test_persona_loader.py
git commit -m "feat(personas): discover and validate persona YAML files with fail-fast errors"
```

---

### Task 4: Persona registry

**Files:**
- Modify: `backend/personas/errors.py` (append two classes)
- Create: `backend/personas/registry.py`
- Test: `tests/unit/test_persona_registry.py`

**Interfaces:**
- Consumes: `ProgrammingPersona` (Task 2), `PersonaError` (Task 3), `make_persona` (Task 2).
- Produces:
  - `backend.personas.errors.DuplicatePersonaError(persona_id: str)` — attribute `persona_id`, message `"Duplicate persona id '<id>'"`.
  - `backend.personas.errors.UnknownPersonaError(persona_id: str, available: Sequence[str])` — attributes `persona_id`, `available: tuple[str, ...]`, message `"Unknown persona '<id>'. Available: a, b"`.
  - `backend.personas.registry.PersonaRegistry(personas: Iterable[ProgrammingPersona])` with `ids -> list[str]` (property, sorted), `get(persona_id: str) -> ProgrammingPersona`, `all() -> list[ProgrammingPersona]` (sorted by id), `__len__() -> int`.

- [ ] **Step 1: Write the failing tests**

`tests/unit/test_persona_registry.py`:

```python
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
```

- [ ] **Step 2: Run tests to verify they fail**

Run: `uv run pytest tests/unit/test_persona_registry.py -v`
Expected: FAIL at collection — `ImportError: cannot import name 'DuplicatePersonaError'`

- [ ] **Step 3: Append to `backend/personas/errors.py`**

Change the import line at the top to:

```python
from collections.abc import Sequence
from pathlib import Path
```

Append at the end of the file:

```python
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
        super().__init__(
            f"Unknown persona '{persona_id}'. Available: {', '.join(self.available)}"
        )
```

- [ ] **Step 4: Write `backend/personas/registry.py`**

```python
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
```

- [ ] **Step 5: Run tests to verify they pass**

Run: `uv run pytest tests/unit/test_persona_registry.py -v`
Expected: all PASS.

- [ ] **Step 6: Run all checks and commit**

```bash
uv run ruff check --fix . && uv run ruff format . && uv run mypy backend && uv run pytest
git add backend/personas/errors.py backend/personas/registry.py tests/unit/test_persona_registry.py
git commit -m "feat(personas): add immutable persona registry with duplicate detection"
```

---

### Task 5: Persona resolver and switching

**Files:**
- Create: `backend/personas/resolver.py`
- Test: `tests/unit/test_persona_resolver.py`

**Interfaces:**
- Consumes: `PersonaRegistry` (Task 4), `UnknownPersonaError` (Task 4), `PersonaSummary` (Task 2).
- Produces: `backend.personas.resolver.PersonaResolver(registry: PersonaRegistry, default_persona_id: str)` with `default_persona_id -> str` (property), `resolve(persona_id: str | None = None) -> ProgrammingPersona`, `available() -> list[PersonaSummary]`.

- [ ] **Step 1: Write the failing tests**

`tests/unit/test_persona_resolver.py`:

```python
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
```

- [ ] **Step 2: Run tests to verify they fail**

Run: `uv run pytest tests/unit/test_persona_resolver.py -v`
Expected: FAIL at collection — `ModuleNotFoundError: No module named 'backend.personas.resolver'`

- [ ] **Step 3: Write `backend/personas/resolver.py`**

```python
"""Selects the programming persona for a request or workflow."""

from backend.personas.registry import PersonaRegistry
from backend.personas.schema import PersonaSummary, ProgrammingPersona


class PersonaResolver:
    """Resolves the explicitly requested persona, falling back to the configured default.

    Resolution is stateless: switching personas never mutates shared state, so learning
    history keyed by engineer survives persona switches.
    """

    def __init__(self, registry: PersonaRegistry, default_persona_id: str) -> None:
        self._registry = registry
        self._default = registry.get(default_persona_id)

    @property
    def default_persona_id(self) -> str:
        return self._default.id

    def resolve(self, persona_id: str | None = None) -> ProgrammingPersona:
        if persona_id is None:
            return self._default
        return self._registry.get(persona_id)

    def available(self) -> list[PersonaSummary]:
        return [PersonaSummary.from_persona(persona) for persona in self._registry.all()]
```

- [ ] **Step 4: Run tests to verify they pass**

Run: `uv run pytest tests/unit/test_persona_resolver.py -v`
Expected: all PASS.

- [ ] **Step 5: Run all checks and commit**

```bash
uv run ruff check --fix . && uv run ruff format . && uv run mypy backend && uv run pytest
git add backend/personas/resolver.py tests/unit/test_persona_resolver.py
git commit -m "feat(personas): add stateless persona resolver with default fallback"
```

---

### Task 6: Java and Python starter personas

**Files:**
- Create: `personas/java/persona.yaml`, `personas/python/persona.yaml`
- Test: `tests/unit/test_shipped_personas.py`

**Interfaces:**
- Consumes: `load_personas` (Task 3), `CompetencyScope` (Task 2).
- Produces: shipped personas `java@1.0.0` and `python@1.0.0` under `<repo>/personas`.

- [ ] **Step 1: Write the failing tests**

`tests/unit/test_shipped_personas.py`:

```python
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
```

- [ ] **Step 2: Run tests to verify they fail**

Run: `uv run pytest tests/unit/test_shipped_personas.py -v`
Expected: FAIL — `PersonaConfigError: .../personas: persona directory does not exist`

- [ ] **Step 3: Write `personas/java/persona.yaml`**

```yaml
# Programming persona: Java / JVM / Spring Boot
# Synthetic starter content. Schema and versioning rules: docs/PERSONA_ARCHITECTURE.md
schema_version: 1
id: java
version: "1.0.0"
display_name: Java / JVM / Spring Boot
language: Java
runtime: JVM (HotSpot)
primary_framework: Spring Boot
summary: >-
  Statically typed, object-oriented language compiled to bytecode and executed on the
  Java Virtual Machine, where the JIT compiler optimises hot code paths at runtime.
  Commonly used with Spring Boot for backend services.

fundamentals:
  summary: >-
    Java is statically and nominally typed. Code is organised into classes and interfaces
    inside packages and modules, with checked and unchecked exceptions for error handling.
  key_concepts:
    - Primitive types versus reference types and autoboxing
    - Classes, interfaces, records and sealed types
    - Generics and type erasure
    - Checked versus unchecked exceptions
    - The equals and hashCode contract
    - Collections framework and streams

runtime_model:
  summary: >-
    javac compiles source to platform-neutral bytecode. The JVM loads classes on demand,
    verifies them, interprets bytecode and progressively JIT-compiles hot methods to native code.
  key_concepts:
    - Bytecode and the class file format
    - Class loading, linking and initialisation
    - Tiered JIT compilation (C1 and C2) and deoptimisation
    - JVM warm-up and its effect on latency measurements
    - Ahead-of-time compilation options such as GraalVM native image
  tools: [javac, java, javap]

memory_management:
  summary: >-
    Objects are allocated on a garbage-collected heap; each thread has its own stack for
    frames and local primitives. Modern collectors are generational and mostly concurrent.
  key_concepts:
    - Heap versus stack allocation
    - The generational hypothesis and young and old generations
    - G1 versus ZGC trade-offs between throughput and pause time
    - Memory leaks through lingering references in caches, listeners and ThreadLocal
    - Escape analysis
  tools: [jcmd, jmap, Eclipse Memory Analyzer, VisualVM]

concurrency_model:
  summary: >-
    Shared-memory, multi-threaded concurrency governed by the Java Memory Model. Platform
    threads map to OS threads; virtual threads (Java 21 and later) make blocking I/O cheap
    at high concurrency.
  key_concepts:
    - The Java Memory Model and happens-before
    - synchronized, volatile and java.util.concurrent locks
    - Executors, CompletableFuture and structured concurrency
    - Virtual threads and carrier-thread pinning
    - Thread-safe collections and atomic variables
  tools: [jstack, Java Flight Recorder]

ecosystem:
  summary: >-
    A mature ecosystem centred on Spring for enterprise services, with strong tooling for
    persistence, messaging, observability and testing.
  key_concepts:
    - Dependency injection and inversion of control
    - Auto-configuration and starters in Spring Boot
    - JPA and Hibernate object-relational mapping
    - Actuator health and metrics endpoints
  tools: [Spring Boot, Spring Data JPA, Hibernate, Micrometer, Jackson]

package_management:
  summary: >-
    Dependencies are resolved from Maven Central using Maven or Gradle, with transitive
    resolution managed through dependency management sections and BOMs.
  key_concepts:
    - Coordinates (groupId, artifactId, version)
    - Dependency scopes
    - BOMs and dependency management
    - Transitive dependency conflicts
  tools: [Maven, Gradle]

testing:
  summary: >-
    Unit tests with JUnit 5 and test doubles, plus slice and integration tests that start part
    or all of the Spring context, often against real dependencies in disposable containers.
  key_concepts:
    - JUnit 5 lifecycle and parameterised tests
    - Mocks versus fakes versus real collaborators
    - Spring test slices such as WebMvcTest and DataJpaTest
    - Integration tests with disposable containers
  tools: [JUnit 5, AssertJ, Mockito, Testcontainers]

debugging:
  summary: >-
    Debug interactively with breakpoints, then use JVM diagnostics for production-like
    problems: thread dumps for hangs, heap dumps for memory, flight recordings for latency.
  key_concepts:
    - Reading stack traces and exception chains
    - Remote debugging via JDWP
    - Thread dump analysis for deadlocks and contention
    - Heap dump analysis for leaks
    - Low-overhead profiling with event recording
  tools: [IDE debugger, jdb, jstack, jcmd, Java Flight Recorder, JDK Mission Control]

idioms:
  - name: Records for immutable value objects
    description: >-
      Use records for data carriers so equality, hashing and immutability are correct by
      construction.
  - name: Constructor injection
    description: >-
      Inject dependencies through constructors so required collaborators are explicit and
      objects are testable without a container.
  - name: Try-with-resources
    description: >-
      Manage closeable resources with try-with-resources so they are released even when
      exceptions occur.
  - name: Optional for absent return values
    description: >-
      Return Optional instead of null from lookups, but do not use it for fields or
      parameters.

exercises:
  - id: java-ex-001
    title: Make a request counter thread-safe
    topic: performance_and_reliability
    learning_mode: practice
    difficulty: intermediate
    prompt: >-
      A Spring service increments a plain long field on every request and occasionally
      reports lower totals than expected under load. Explain why, write a test that exposes
      the race, then fix it. Compare at least two fixes and their trade-offs.
  - id: java-ex-002
    title: Explain a slow first request
    topic: debugging_and_troubleshooting
    learning_mode: reverse_engineer
    difficulty: beginner
    prompt: >-
      A small Spring Boot service answers its first request far more slowly than later ones.
      Explain which JVM and framework start-up behaviours contribute, and how you would
      measure each one.
  - id: java-ex-003
    title: Delegate and review a repository implementation
    topic: agentic_engineering_practices
    learning_mode: agent_orchestration
    difficulty: intermediate
    prompt: >-
      Write a delegation brief asking a coding agent to implement a JPA repository with a
      paginated search query. Then review the generated code for N+1 queries, missing
      indexes, transaction boundaries and untested edge cases, and list what you would
      verify yourself before accepting it.

assessment_criteria:
  - id: java-ac-001
    scope: shared
    description: >-
      Can identify a race condition and justify a synchronisation strategy in terms of
      correctness and contention.
  - id: java-ac-002
    scope: language
    description: >-
      Can explain the equals and hashCode contract and the consequences of violating it in
      hash-based collections.
  - id: java-ac-003
    scope: language
    description: Can explain type erasure and how it limits generic code at runtime.
  - id: java-ac-004
    scope: runtime
    description: >-
      Can explain JIT warm-up and why naive micro-benchmarks on the JVM are misleading.
  - id: java-ac-005
    scope: runtime
    description: >-
      Can choose between garbage collectors based on throughput and pause-time requirements.
```

- [ ] **Step 4: Write `personas/python/persona.yaml`**

```yaml
# Programming persona: Python / CPython / FastAPI
# Synthetic starter content. Schema and versioning rules: docs/PERSONA_ARCHITECTURE.md
schema_version: 1
id: python
version: "1.0.0"
display_name: Python / CPython / FastAPI
language: Python
runtime: CPython
primary_framework: FastAPI
summary: >-
  Dynamically and strongly typed language with optional static type hints, executed by the
  CPython reference interpreter. Commonly used with FastAPI and Pydantic for typed web APIs.

fundamentals:
  summary: >-
    Everything is an object, and names are bound to objects rather than holding values.
    Type hints are optional and checked by external tools, not by the interpreter.
  key_concepts:
    - Names, objects and mutability
    - Duck typing and protocols
    - Type hints and static type checking
    - Exceptions and context managers
    - Iterators, generators and comprehensions
    - Data classes and Pydantic models

runtime_model:
  summary: >-
    CPython compiles source to bytecode and executes it in a stack-based evaluation loop.
    In standard builds the global interpreter lock lets only one thread execute Python
    bytecode at a time.
  key_concepts:
    - Compilation to bytecode and pyc caching
    - The evaluation loop and the global interpreter lock (GIL)
    - The import system and module caching
    - C extensions and the cost of crossing into native code
    - Free-threaded builds and their trade-offs
  tools: [python, dis, importlib]

memory_management:
  summary: >-
    Objects live on a private heap managed by reference counting, supplemented by a cyclic
    garbage collector for reference cycles.
  key_concepts:
    - Reference counting and deterministic deallocation
    - Cyclic garbage collection and generations
    - The small-object allocator (pymalloc)
    - Leaks through global caches, closures and lingering references
    - Memory cost of objects versus arrays
  tools: [tracemalloc, gc, memray]

concurrency_model:
  summary: >-
    Cooperative single-threaded concurrency with asyncio for I/O-bound work, threads for
    blocking I/O, and processes for CPU-bound parallelism because of the GIL.
  key_concepts:
    - The asyncio event loop, coroutines and tasks
    - Blocking calls inside async code
    - Threads, the GIL and I/O-bound workloads
    - Process pools for CPU-bound work
    - Structured concurrency with TaskGroup
  tools: [asyncio, concurrent.futures, multiprocessing]

ecosystem:
  summary: >-
    A broad ecosystem; for backend services FastAPI combines type hints, Pydantic validation
    and ASGI servers, with SQLAlchemy for persistence.
  key_concepts:
    - ASGI versus WSGI
    - Request validation with Pydantic models
    - Dependency injection in FastAPI
    - SQLAlchemy Core and ORM
  tools: [FastAPI, Pydantic, SQLAlchemy, Uvicorn, httpx]

package_management:
  summary: >-
    Packages come from PyPI and are installed into isolated virtual environments. Modern
    projects declare dependencies in pyproject.toml and pin them with a lockfile.
  key_concepts:
    - Virtual environments and interpreter isolation
    - pyproject.toml and dependency groups
    - Lockfiles and reproducible installs
    - Wheels versus source distributions
  tools: [uv, pip, Poetry]

testing:
  summary: >-
    pytest with plain assert statements and fixtures for setup, plus API tests through an
    in-process test client and integration tests against real dependencies.
  key_concepts:
    - pytest fixtures and parametrisation
    - Fakes versus mocks
    - Testing FastAPI apps with TestClient and dependency overrides
    - Property-based testing
  tools: [pytest, unittest.mock, Hypothesis, httpx]

debugging:
  summary: >-
    Read tracebacks from the bottom up, debug interactively with pdb or an IDE, and profile
    CPU and memory when behaviour is correct but slow.
  key_concepts:
    - Reading tracebacks and exception chaining
    - Interactive debugging with breakpoint()
    - Logging configuration and levels
    - CPU profiling with sampling profilers
    - Debugging asyncio with debug mode and un-awaited coroutine warnings
  tools: [pdb, IDE debugger, cProfile, py-spy, tracemalloc]

idioms:
  - name: Context managers for resources
    description: >-
      Use with-statements so files, connections and locks are released even when exceptions
      occur.
  - name: EAFP over LBYL
    description: >-
      Prefer attempting an operation and handling the specific exception over pre-checking
      conditions that can change before you act.
  - name: Comprehensions and generators
    description: >-
      Build collections with comprehensions and stream large data with generators instead of
      manual accumulation loops.
  - name: Explicit types at boundaries
    description: >-
      Validate external input with Pydantic models and type public functions so tools can
      check contracts.

exercises:
  - id: python-ex-001
    title: Find the blocking call in an async endpoint
    topic: performance_and_reliability
    learning_mode: reverse_engineer
    difficulty: intermediate
    prompt: >-
      A FastAPI endpoint declared with async def calls a synchronous HTTP client, and latency
      collapses under concurrent load. Explain what happens to the event loop, then propose
      and compare at least two fixes.
  - id: python-ex-002
    title: Test a validation boundary
    topic: testing_strategies
    learning_mode: practice
    difficulty: beginner
    prompt: >-
      Write a Pydantic request model for creating a learning goal (title, target date,
      priority) and a parametrised pytest suite proving that valid input is accepted and each
      invalid case is rejected with a useful error.
  - id: python-ex-003
    title: Compare I/O concurrency with the JVM
    topic: system_design
    learning_mode: compare
    difficulty: advanced
    prompt: >-
      A service must call three downstream APIs per request at 2,000 requests per second.
      Compare an asyncio design in Python with a virtual-thread design in Java: resource
      usage, failure handling, back-pressure and how you would load-test each.

assessment_criteria:
  - id: python-ac-001
    scope: shared
    description: >-
      Can design tests that separate valid from invalid input at a system boundary and
      explain what each test proves.
  - id: python-ac-002
    scope: language
    description: >-
      Can explain name binding and mutability, including the mutable default argument
      pitfall.
  - id: python-ac-003
    scope: language
    description: Can explain the difference between type hints and runtime validation.
  - id: python-ac-004
    scope: runtime
    description: Can explain how the GIL affects CPU-bound versus I/O-bound workloads.
  - id: python-ac-005
    scope: runtime
    description: >-
      Can identify blocking calls in asyncio code and explain their effect on the event loop.
```

- [ ] **Step 5: Run tests to verify they pass**

Run: `uv run pytest tests/unit/test_shipped_personas.py -v`
Expected: all PASS.

- [ ] **Step 6: Run all checks and commit**

```bash
uv run ruff check --fix . && uv run ruff format . && uv run mypy backend && uv run pytest
git add personas tests/unit/test_shipped_personas.py
git commit -m "feat(personas): add Java and Python starter persona definitions"
```

---

### Task 7: Settings and structured logging

**Files:**
- Create: `backend/config.py`, `backend/logging_config.py`, `.env.example`
- Test: `tests/unit/test_config.py`, `tests/unit/test_logging_config.py`

**Interfaces:**
- Produces:
  - `backend.config`: `PROJECT_ROOT: Path`, `DEFAULT_PERSONAS_DIR: Path`, `Settings(BaseSettings)` with fields `log_level: Literal["DEBUG","INFO","WARNING","ERROR","CRITICAL"] = "INFO"`, `database_url: str`, `personas_dir: Path`, `default_persona_id: str = "python"`, `llm_provider: str = "fake"`, `llm_model: str = "fake-model"`, `db_health_timeout_seconds: int = 2` (> 0). Tests construct with `Settings(_env_file=None, ...)`.
  - `backend.logging_config`: `KeyValueFormatter(logging.Formatter)`, `configure_logging(level: str) -> None`.

- [ ] **Step 1: Write the failing tests**

`tests/unit/test_config.py`:

```python
from collections.abc import Iterator
from pathlib import Path

import pytest
from pydantic import ValidationError

from backend.config import DEFAULT_PERSONAS_DIR, Settings

ENV_VARS = (
    "LOG_LEVEL",
    "DATABASE_URL",
    "PERSONAS_DIR",
    "DEFAULT_PERSONA_ID",
    "LLM_PROVIDER",
    "LLM_MODEL",
    "DB_HEALTH_TIMEOUT_SECONDS",
)


@pytest.fixture(autouse=True)
def clean_env(monkeypatch: pytest.MonkeyPatch) -> Iterator[None]:
    for name in ENV_VARS:
        monkeypatch.delenv(name, raising=False)
    yield


def test_defaults() -> None:
    settings = Settings(_env_file=None)

    assert settings.log_level == "INFO"
    assert settings.database_url == "postgresql+psycopg://twin:twin@localhost:5432/twin"
    assert settings.personas_dir == DEFAULT_PERSONAS_DIR
    assert settings.default_persona_id == "python"
    assert settings.llm_provider == "fake"
    assert settings.llm_model == "fake-model"
    assert settings.db_health_timeout_seconds == 2


def test_default_personas_dir_points_at_repo_personas() -> None:
    assert DEFAULT_PERSONAS_DIR == Path(__file__).resolve().parents[2] / "personas"
    assert DEFAULT_PERSONAS_DIR.is_dir()


def test_environment_overrides_defaults(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setenv("DEFAULT_PERSONA_ID", "java")
    monkeypatch.setenv("PERSONAS_DIR", str(tmp_path))
    monkeypatch.setenv("DB_HEALTH_TIMEOUT_SECONDS", "5")

    settings = Settings(_env_file=None)

    assert settings.default_persona_id == "java"
    assert settings.personas_dir == tmp_path
    assert settings.db_health_timeout_seconds == 5


def test_dotenv_file_is_read_and_unrelated_keys_ignored(tmp_path: Path) -> None:
    env_file = tmp_path / ".env"
    env_file.write_text("LLM_MODEL=from-dotenv\nPOSTGRES_USER=twin\n", encoding="utf-8")

    settings = Settings(_env_file=env_file)

    assert settings.llm_model == "from-dotenv"


def test_invalid_log_level_is_rejected() -> None:
    with pytest.raises(ValidationError, match="log_level"):
        Settings(_env_file=None, log_level="LOUD")


def test_non_positive_health_timeout_is_rejected() -> None:
    with pytest.raises(ValidationError, match="db_health_timeout_seconds"):
        Settings(_env_file=None, db_health_timeout_seconds=0)
```

`tests/unit/test_logging_config.py`:

```python
import logging

from backend.logging_config import KeyValueFormatter, configure_logging


def _record(message: str) -> logging.LogRecord:
    return logging.LogRecord("twin.test", logging.INFO, __file__, 1, message, None, None)


def test_formats_extra_fields_as_sorted_key_value_pairs() -> None:
    record = _record("personas loaded")
    record.personas = "java@1.0.0,python@1.0.0"
    record.default_persona = "python"

    output = KeyValueFormatter().format(record)

    assert output.endswith(
        "INFO twin.test personas loaded default_persona=python personas=java@1.0.0,python@1.0.0"
    )


def test_formats_plain_message_without_trailing_pairs() -> None:
    output = KeyValueFormatter().format(_record("hello"))

    assert output.endswith("INFO twin.test hello")


def test_configure_logging_is_idempotent_and_sets_level() -> None:
    root = logging.getLogger()
    original_level = root.level
    try:
        configure_logging("DEBUG")
        configure_logging("WARNING")

        ours = [h for h in root.handlers if isinstance(h.formatter, KeyValueFormatter)]
        assert len(ours) == 1
        assert root.level == logging.WARNING
    finally:
        root.handlers = [
            h for h in root.handlers if not isinstance(h.formatter, KeyValueFormatter)
        ]
        root.setLevel(original_level)
```

- [ ] **Step 2: Run tests to verify they fail**

Run: `uv run pytest tests/unit/test_config.py tests/unit/test_logging_config.py -v`
Expected: FAIL at collection — `ModuleNotFoundError: No module named 'backend.config'` and `'backend.logging_config'`

- [ ] **Step 3: Write `backend/config.py`**

```python
"""Environment-driven application configuration."""

from pathlib import Path
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PERSONAS_DIR = PROJECT_ROOT / "personas"

LogLevel = Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]


class Settings(BaseSettings):
    """Reads environment variables and an optional `.env` file in the working directory."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    log_level: LogLevel = "INFO"
    database_url: str = "postgresql+psycopg://twin:twin@localhost:5432/twin"
    personas_dir: Path = DEFAULT_PERSONAS_DIR
    default_persona_id: str = "python"
    llm_provider: str = "fake"
    llm_model: str = "fake-model"
    db_health_timeout_seconds: int = Field(default=2, gt=0)
```

`extra="ignore"` is required because the shared `.env` also holds `POSTGRES_*` variables for Docker Compose.

- [ ] **Step 4: Write `backend/logging_config.py`**

```python
"""Stdlib logging with `key=value` structured fields taken from `extra={...}`."""

import logging

_HANDLER_NAME = "engineering-judgement-coach"
_STANDARD_RECORD_ATTRS = frozenset(
    vars(logging.LogRecord("", 0, "", 0, "", None, None))
) | {"message", "asctime", "color_message"}


class KeyValueFormatter(logging.Formatter):
    def __init__(self) -> None:
        super().__init__(fmt="%(asctime)s %(levelname)s %(name)s %(message)s")

    def formatMessage(self, record: logging.LogRecord) -> str:
        base = super().formatMessage(record)
        extras = {
            key: value
            for key, value in vars(record).items()
            if key not in _STANDARD_RECORD_ATTRS
        }
        if not extras:
            return base
        pairs = " ".join(f"{key}={value}" for key, value in sorted(extras.items()))
        return f"{base} {pairs}"


def configure_logging(level: str) -> None:
    """Install one key=value handler on the root logger, replacing any previous one."""
    handler = logging.StreamHandler()
    handler.set_name(_HANDLER_NAME)
    handler.setFormatter(KeyValueFormatter())
    root = logging.getLogger()
    root.handlers = [h for h in root.handlers if h.get_name() != _HANDLER_NAME] + [handler]
    root.setLevel(level)
```

Only our own handler is replaced, so pytest's `caplog` handler and uvicorn's loggers are left alone.

- [ ] **Step 5: Write `.env.example`**

```dotenv
# Copy to .env and adjust. Never commit .env.
LOG_LEVEL=INFO
DATABASE_URL=postgresql+psycopg://twin:twin@localhost:5432/twin
DEFAULT_PERSONA_ID=python
LLM_PROVIDER=fake
LLM_MODEL=fake-model
DB_HEALTH_TIMEOUT_SECONDS=2
# PERSONAS_DIR defaults to <repo>/personas
# PERSONAS_DIR=/absolute/path/to/personas
```

- [ ] **Step 6: Run tests to verify they pass**

Run: `uv run pytest tests/unit/test_config.py tests/unit/test_logging_config.py -v`
Expected: all PASS.

- [ ] **Step 7: Run all checks and commit**

```bash
uv run ruff check --fix . && uv run ruff format . && uv run mypy backend && uv run pytest
git add backend/config.py backend/logging_config.py .env.example tests/unit/test_config.py tests/unit/test_logging_config.py
git commit -m "feat: add environment-driven settings and key=value structured logging"
```

---

### Task 8: Provider-neutral LLM interface and fake provider

**Files:**
- Create: `backend/providers/__init__.py` (empty), `backend/providers/base.py`, `backend/providers/fake.py`, `backend/providers/factory.py`
- Test: `tests/unit/test_llm_providers.py`

**Interfaces:**
- Consumes: `Settings` (Task 7).
- Produces:
  - `backend.providers.base`: `LLMMessage(role: Literal["system","user","assistant"], content: str)`, `LLMRequest(messages: tuple[LLMMessage, ...] (min 1), model: str | None = None, temperature: float = 0.2 (0–2), max_tokens: int | None = None (>0))`, `TokenUsage(input_tokens: int, output_tokens: int)`, `LLMResponse(content: str, model: str, provider: str, usage: TokenUsage | None = None)`, `LLMProviderError(Exception)`, `LLMProvider(ABC)` with class attr `name: str` and `async def complete(self, request: LLMRequest) -> LLMResponse`.
  - `backend.providers.fake.FakeLLMProvider(default_model: str, responses: Sequence[str] | None = None)` with `name = "fake"`, `requests: list[LLMRequest]`.
  - `backend.providers.factory.create_llm_provider(settings: Settings) -> LLMProvider`.

- [ ] **Step 1: Write the failing tests**

`tests/unit/test_llm_providers.py`:

```python
import asyncio

import pytest
from pydantic import ValidationError

from backend.config import Settings
from backend.providers.base import LLMMessage, LLMProvider, LLMProviderError, LLMRequest
from backend.providers.factory import create_llm_provider
from backend.providers.fake import FakeLLMProvider


def _request(*contents: str, model: str | None = None) -> LLMRequest:
    return LLMRequest(
        messages=tuple(LLMMessage(role="user", content=content) for content in contents),
        model=model,
    )


def test_fake_returns_scripted_responses_in_order_then_echoes() -> None:
    provider = FakeLLMProvider(default_model="fake-model", responses=["first", "second"])

    contents = [asyncio.run(provider.complete(_request("hi"))).content for _ in range(3)]

    assert contents == ["first", "second", "[fake] hi"]


def test_fake_echoes_last_user_message() -> None:
    provider = FakeLLMProvider(default_model="fake-model")
    request = LLMRequest(
        messages=(
            LLMMessage(role="system", content="You are a tutor."),
            LLMMessage(role="user", content="Explain the GIL."),
            LLMMessage(role="assistant", content="What do you already know?"),
            LLMMessage(role="user", content="It is a lock."),
        )
    )

    response = asyncio.run(provider.complete(request))

    assert response.content == "[fake] It is a lock."
    assert response.provider == "fake"


def test_fake_records_requests() -> None:
    provider = FakeLLMProvider(default_model="fake-model")
    request = _request("hello")

    asyncio.run(provider.complete(request))

    assert provider.requests == [request]


def test_fake_uses_requested_model_or_default() -> None:
    provider = FakeLLMProvider(default_model="fake-model")

    assert asyncio.run(provider.complete(_request("a"))).model == "fake-model"
    assert asyncio.run(provider.complete(_request("a", model="other"))).model == "other"


def test_request_requires_at_least_one_message() -> None:
    with pytest.raises(ValidationError, match="messages"):
        LLMRequest(messages=())


def test_request_rejects_out_of_range_temperature() -> None:
    with pytest.raises(ValidationError, match="temperature"):
        LLMRequest(messages=(LLMMessage(role="user", content="x"),), temperature=3.0)


def test_message_rejects_unknown_role() -> None:
    with pytest.raises(ValidationError, match="role"):
        LLMMessage(role="tool", content="x")  # type: ignore[arg-type]


def test_factory_returns_fake_provider_with_configured_model() -> None:
    provider = create_llm_provider(Settings(_env_file=None, llm_model="tutor-model"))

    assert isinstance(provider, FakeLLMProvider)
    assert isinstance(provider, LLMProvider)
    assert asyncio.run(provider.complete(_request("x"))).model == "tutor-model"


def test_factory_rejects_unsupported_provider() -> None:
    with pytest.raises(LLMProviderError, match="Unsupported LLM_PROVIDER 'openai'"):
        create_llm_provider(Settings(_env_file=None, llm_provider="openai"))
```

- [ ] **Step 2: Run tests to verify they fail**

Run: `uv run pytest tests/unit/test_llm_providers.py -v`
Expected: FAIL at collection — `ModuleNotFoundError: No module named 'backend.providers'`

- [ ] **Step 3: Write `backend/providers/base.py`**

```python
"""Provider-neutral LLM interface. Vendor SDKs live only in concrete provider modules."""

from abc import ABC, abstractmethod
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class _LLMModel(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")


class LLMMessage(_LLMModel):
    role: Literal["system", "user", "assistant"]
    content: str


class LLMRequest(_LLMModel):
    messages: tuple[LLMMessage, ...] = Field(min_length=1)
    model: str | None = None
    temperature: float = Field(default=0.2, ge=0.0, le=2.0)
    max_tokens: int | None = Field(default=None, gt=0)


class TokenUsage(_LLMModel):
    input_tokens: int = Field(ge=0)
    output_tokens: int = Field(ge=0)


class LLMResponse(_LLMModel):
    content: str
    model: str
    provider: str
    usage: TokenUsage | None = None


class LLMProviderError(Exception):
    """A provider is misconfigured or a completion request failed."""


class LLMProvider(ABC):
    name: str

    @abstractmethod
    async def complete(self, request: LLMRequest) -> LLMResponse:
        """Return a completion for `request`; raise LLMProviderError on failure."""
```

- [ ] **Step 4: Write `backend/providers/fake.py`**

```python
"""Deterministic, offline LLM provider for tests and local development."""

from collections import deque
from collections.abc import Sequence

from backend.providers.base import LLMProvider, LLMRequest, LLMResponse


class FakeLLMProvider(LLMProvider):
    name = "fake"

    def __init__(self, default_model: str, responses: Sequence[str] | None = None) -> None:
        self._default_model = default_model
        self._responses: deque[str] = deque(responses or ())
        self.requests: list[LLMRequest] = []

    async def complete(self, request: LLMRequest) -> LLMResponse:
        self.requests.append(request)
        content = self._responses.popleft() if self._responses else self._echo(request)
        return LLMResponse(
            content=content,
            model=request.model or self._default_model,
            provider=self.name,
        )

    @staticmethod
    def _echo(request: LLMRequest) -> str:
        last_user_message = next(
            (message.content for message in reversed(request.messages) if message.role == "user"),
            "",
        )
        return f"[fake] {last_user_message}"
```

- [ ] **Step 5: Write `backend/providers/factory.py`**

```python
"""Maps configuration to a concrete LLM provider."""

from backend.config import Settings
from backend.providers.base import LLMProvider, LLMProviderError
from backend.providers.fake import FakeLLMProvider


def create_llm_provider(settings: Settings) -> LLMProvider:
    if settings.llm_provider == FakeLLMProvider.name:
        return FakeLLMProvider(default_model=settings.llm_model)
    raise LLMProviderError(
        f"Unsupported LLM_PROVIDER '{settings.llm_provider}'. Supported: {FakeLLMProvider.name}"
    )
```

- [ ] **Step 6: Run tests to verify they pass**

Run: `uv run pytest tests/unit/test_llm_providers.py -v`
Expected: all PASS.

- [ ] **Step 7: Run all checks and commit**

```bash
uv run ruff check --fix . && uv run ruff format . && uv run mypy backend && uv run pytest
git add backend/providers tests/unit/test_llm_providers.py
git commit -m "feat(providers): add provider-neutral LLM interface with deterministic fake"
```

---

### Task 9: Database engine, health ping and local Postgres

**Files:**
- Create: `backend/persistence/__init__.py` (empty), `backend/persistence/database.py`, `docker-compose.yml`
- Modify: `.env.example` (append Compose variables)
- Test: `tests/unit/test_database.py`

**Interfaces:**
- Produces: `backend.persistence.database`: `create_db_engine(database_url: str, connect_timeout_seconds: int) -> Engine`, `create_session_factory(engine: Engine) -> sessionmaker[Session]`, `ping_database(engine: Engine) -> bool`.

- [ ] **Step 1: Write the failing tests**

`tests/unit/test_database.py`:

```python
import logging

import pytest
from sqlalchemy import create_engine, text

from backend.persistence.database import create_db_engine, create_session_factory, ping_database

UNREACHABLE_URL = "postgresql+psycopg://twin:twin@127.0.0.1:1/twin"


def test_engine_uses_psycopg_driver_without_connecting() -> None:
    engine = create_db_engine(UNREACHABLE_URL, connect_timeout_seconds=1)

    assert engine.url.drivername == "postgresql+psycopg"
    engine.dispose()


def test_ping_succeeds_against_reachable_database() -> None:
    engine = create_engine("sqlite://")

    assert ping_database(engine) is True


def test_ping_fails_gracefully_and_logs_warning(caplog: pytest.LogCaptureFixture) -> None:
    engine = create_db_engine(UNREACHABLE_URL, connect_timeout_seconds=1)

    with caplog.at_level(logging.WARNING, logger="backend.persistence.database"):
        assert ping_database(engine) is False

    assert "database ping failed" in caplog.text
    engine.dispose()


def test_session_factory_produces_working_sessions() -> None:
    session_factory = create_session_factory(create_engine("sqlite://"))

    with session_factory() as session:
        assert session.execute(text("SELECT 1")).scalar_one() == 1
```

- [ ] **Step 2: Run tests to verify they fail**

Run: `uv run pytest tests/unit/test_database.py -v`
Expected: FAIL at collection — `ModuleNotFoundError: No module named 'backend.persistence'`

- [ ] **Step 3: Write `backend/persistence/database.py`**

```python
"""Database engine and session construction. Tables and migrations arrive in Milestone 2."""

import logging

from sqlalchemy import Engine, create_engine, text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session, sessionmaker

logger = logging.getLogger(__name__)


def create_db_engine(database_url: str, connect_timeout_seconds: int) -> Engine:
    """Create a lazily connecting PostgreSQL engine (psycopg `connect_timeout` applies)."""
    return create_engine(
        database_url,
        pool_pre_ping=True,
        connect_args={"connect_timeout": connect_timeout_seconds},
    )


def create_session_factory(engine: Engine) -> sessionmaker[Session]:
    return sessionmaker(bind=engine, expire_on_commit=False)


def ping_database(engine: Engine) -> bool:
    """Return True if the database answers `SELECT 1`; log a warning and return False if not."""
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
    except SQLAlchemyError as exc:
        logger.warning("database ping failed", extra={"error": type(exc).__name__})
        return False
    return True
```

- [ ] **Step 4: Run tests to verify they pass**

Run: `uv run pytest tests/unit/test_database.py -v`
Expected: all PASS (the unreachable-ping test finishes in about 1 second or less).

- [ ] **Step 5: Write `docker-compose.yml`**

```yaml
services:
  db:
    image: postgres:16
    environment:
      POSTGRES_USER: ${POSTGRES_USER:-twin}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:-twin}
      POSTGRES_DB: ${POSTGRES_DB:-twin}
    ports:
      - "127.0.0.1:${POSTGRES_PORT:-5432}:5432"
    volumes:
      - twin-db-data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U $${POSTGRES_USER} -d $${POSTGRES_DB}"]
      interval: 5s
      timeout: 3s
      retries: 10

volumes:
  twin-db-data:
```

- [ ] **Step 6: Append Compose variables to `.env.example`**

```dotenv

# Local Docker Compose database (development credentials only).
# If you change POSTGRES_PORT, update DATABASE_URL to match.
POSTGRES_USER=twin
POSTGRES_PASSWORD=twin
POSTGRES_DB=twin
POSTGRES_PORT=5432
```

- [ ] **Step 7: Verify against a real Postgres (manual)**

```bash
colima status || colima start
cp -n .env.example .env
docker-compose up -d db
docker-compose ps
```
Expected: service `db` shows `(healthy)` within about 30 seconds.

```bash
uv run python -c "from backend.persistence.database import create_db_engine, ping_database; print(ping_database(create_db_engine('postgresql+psycopg://twin:twin@localhost:5432/twin', 2)))"
```
Expected: `True`

If port 5432 is already taken by a local Postgres, set `POSTGRES_PORT=5433` and the matching `DATABASE_URL` in `.env`, then rerun.

- [ ] **Step 8: Run all checks and commit**

```bash
uv run ruff check --fix . && uv run ruff format . && uv run mypy backend && uv run pytest
git add backend/persistence docker-compose.yml .env.example tests/unit/test_database.py
git commit -m "feat(persistence): add SQLAlchemy engine, DB ping and Compose Postgres"
```

---

### Task 10: Application factory and HTTP API

**Files:**
- Create: `backend/api/__init__.py` (empty), `backend/api/dependencies.py`, `backend/api/health.py`, `backend/api/personas.py`, `backend/main.py`, `tests/integration/__init__.py` (empty), `tests/integration/conftest.py`
- Test: `tests/integration/test_api.py`

**Interfaces:**
- Consumes: `Settings` (7), `configure_logging` (7), `load_personas` (3), `PersonaRegistry` (4), `PersonaResolver` (5), `PersonaError`, `UnknownPersonaError` (3, 4), `SLUG_PATTERN`, `PersonaSummary`, `ProgrammingPersona` (2), `create_llm_provider`, `LLMProviderError` (8), `create_db_engine`, `create_session_factory`, `ping_database` (9).
- Produces:
  - `backend.api.dependencies`: `DatabasePing = Callable[[], bool]`, `get_persona_resolver(request: Request) -> PersonaResolver`, `get_db_ping(request: Request) -> DatabasePing`.
  - `backend.main`: `create_app(settings: Settings | None = None) -> FastAPI`, module-level `app`.
  - `app.state` attributes: `settings`, `persona_resolver`, `llm_provider`, `db_engine`, `db_session_factory`.

- [ ] **Step 1: Write the test fixtures**

`tests/integration/conftest.py`:

```python
from collections.abc import Iterator

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from backend.api.dependencies import get_db_ping
from backend.config import Settings
from backend.main import create_app

UNREACHABLE_DATABASE_URL = "postgresql+psycopg://twin:twin@127.0.0.1:1/twin"


@pytest.fixture
def settings() -> Settings:
    return Settings(
        _env_file=None,
        database_url=UNREACHABLE_DATABASE_URL,
        db_health_timeout_seconds=1,
    )


@pytest.fixture
def app(settings: Settings) -> FastAPI:
    application = create_app(settings)
    application.dependency_overrides[get_db_ping] = lambda: (lambda: True)
    return application


@pytest.fixture
def client(app: FastAPI) -> Iterator[TestClient]:
    with TestClient(app) as test_client:
        yield test_client
```

`with TestClient(...)` is required: it runs the lifespan that loads personas.

- [ ] **Step 2: Write the failing tests**

`tests/integration/test_api.py`:

```python
from pathlib import Path

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from backend import __version__
from backend.api.dependencies import get_db_ping
from backend.config import Settings
from backend.main import create_app
from backend.personas.errors import PersonaConfigError, UnknownPersonaError
from backend.providers.base import LLMProviderError
from tests.persona_factory import make_persona_data, write_persona


def test_health_reports_ok(client: TestClient) -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "version": __version__,
        "database": "ok",
        "personas_loaded": 2,
    }


def test_health_reports_degraded_when_database_ping_fails(
    app: FastAPI, client: TestClient
) -> None:
    app.dependency_overrides[get_db_ping] = lambda: (lambda: False)

    response = client.get("/health")

    assert response.status_code == 503
    assert response.json()["status"] == "degraded"
    assert response.json()["database"] == "unavailable"


def test_health_uses_real_ping_against_unreachable_database(settings: Settings) -> None:
    with TestClient(create_app(settings)) as client:
        response = client.get("/health")

    assert response.status_code == 503
    assert response.json()["database"] == "unavailable"


def test_lists_persona_summaries(client: TestClient) -> None:
    response = client.get("/personas")

    assert response.status_code == 200
    body = response.json()
    assert [persona["id"] for persona in body] == ["java", "python"]
    assert set(body[0]) == {
        "id",
        "version",
        "display_name",
        "language",
        "runtime",
        "primary_framework",
        "summary",
    }


@pytest.mark.parametrize(
    ("persona_id", "runtime"), [("java", "JVM (HotSpot)"), ("python", "CPython")]
)
def test_gets_full_persona_definition(client: TestClient, persona_id: str, runtime: str) -> None:
    response = client.get(f"/personas/{persona_id}")

    assert response.status_code == 200
    body = response.json()
    assert body["id"] == persona_id
    assert body["runtime"] == runtime
    assert body["version"] == "1.0.0"
    assert len(body["exercises"]) == 3
    assert body["concurrency_model"]["key_concepts"]


def test_unknown_persona_returns_404(client: TestClient) -> None:
    response = client.get("/personas/go")

    assert response.status_code == 404
    assert response.json() == {"detail": "Unknown persona 'go'. Available: java, python"}


@pytest.mark.parametrize("persona_id", ["Java", "java!", "1java"])
def test_malformed_persona_id_returns_422(client: TestClient, persona_id: str) -> None:
    assert client.get(f"/personas/{persona_id}").status_code == 422


def test_startup_fails_on_invalid_persona_directory(settings: Settings, tmp_path: Path) -> None:
    write_persona(tmp_path, "jvm", make_persona_data("java"))
    bad_settings = settings.model_copy(update={"personas_dir": tmp_path})

    with pytest.raises(PersonaConfigError), TestClient(create_app(bad_settings)):
        pass


def test_startup_fails_on_unregistered_default_persona(settings: Settings) -> None:
    bad_settings = settings.model_copy(update={"default_persona_id": "go"})

    with pytest.raises(UnknownPersonaError), TestClient(create_app(bad_settings)):
        pass


def test_startup_fails_on_unsupported_llm_provider(settings: Settings) -> None:
    bad_settings = settings.model_copy(update={"llm_provider": "openai"})

    with pytest.raises(LLMProviderError), TestClient(create_app(bad_settings)):
        pass
```

- [ ] **Step 3: Run tests to verify they fail**

Run: `uv run pytest tests/integration -v`
Expected: FAIL at collection — `ModuleNotFoundError: No module named 'backend.api'`

- [ ] **Step 4: Write `backend/api/dependencies.py`**

```python
"""FastAPI dependencies that expose application-scoped services from `app.state`."""

from collections.abc import Callable

from fastapi import Request
from sqlalchemy import Engine

from backend.persistence.database import ping_database
from backend.personas.resolver import PersonaResolver

DatabasePing = Callable[[], bool]


def get_persona_resolver(request: Request) -> PersonaResolver:
    resolver: PersonaResolver = request.app.state.persona_resolver
    return resolver


def get_db_ping(request: Request) -> DatabasePing:
    engine: Engine = request.app.state.db_engine
    return lambda: ping_database(engine)
```

- [ ] **Step 5: Write `backend/api/health.py`**

```python
from typing import Annotated, Literal

from fastapi import APIRouter, Depends, Response, status
from pydantic import BaseModel

from backend import __version__
from backend.api.dependencies import DatabasePing, get_db_ping, get_persona_resolver
from backend.personas.resolver import PersonaResolver

router = APIRouter(tags=["health"])


class HealthResponse(BaseModel):
    status: Literal["ok", "degraded"]
    version: str
    database: Literal["ok", "unavailable"]
    personas_loaded: int


@router.get("/health", responses={503: {"model": HealthResponse}})
def health(
    response: Response,
    resolver: Annotated[PersonaResolver, Depends(get_persona_resolver)],
    db_ping: Annotated[DatabasePing, Depends(get_db_ping)],
) -> HealthResponse:
    database_ok = db_ping()
    if not database_ok:
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    return HealthResponse(
        status="ok" if database_ok else "degraded",
        version=__version__,
        database="ok" if database_ok else "unavailable",
        personas_loaded=len(resolver.available()),
    )
```

The handler is a plain `def`, so FastAPI runs the blocking DB ping in its threadpool.

- [ ] **Step 6: Write `backend/api/personas.py`**

```python
from typing import Annotated

from fastapi import APIRouter, Depends, Path

from backend.api.dependencies import get_persona_resolver
from backend.personas.resolver import PersonaResolver
from backend.personas.schema import SLUG_PATTERN, PersonaSummary, ProgrammingPersona

router = APIRouter(prefix="/personas", tags=["personas"])

Resolver = Annotated[PersonaResolver, Depends(get_persona_resolver)]
PersonaId = Annotated[str, Path(pattern=SLUG_PATTERN, max_length=64)]


@router.get("")
def list_personas(resolver: Resolver) -> list[PersonaSummary]:
    return resolver.available()


@router.get("/{persona_id}", responses={404: {"description": "Unknown persona"}})
def get_persona(persona_id: PersonaId, resolver: Resolver) -> ProgrammingPersona:
    return resolver.resolve(persona_id)
```

- [ ] **Step 7: Write `backend/main.py`**

```python
"""Application factory: wires configuration, personas, LLM provider and database."""

import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from backend import __version__
from backend.api import health, personas
from backend.config import Settings
from backend.logging_config import configure_logging
from backend.persistence.database import create_db_engine, create_session_factory
from backend.personas.errors import PersonaError, UnknownPersonaError
from backend.personas.loader import load_personas
from backend.personas.registry import PersonaRegistry
from backend.personas.resolver import PersonaResolver
from backend.providers.base import LLMProviderError
from backend.providers.factory import create_llm_provider

logger = logging.getLogger(__name__)


def create_app(settings: Settings | None = None) -> FastAPI:
    app_settings = settings or Settings()
    configure_logging(app_settings.log_level)

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        try:
            loaded = load_personas(app_settings.personas_dir)
            resolver = PersonaResolver(
                PersonaRegistry(loaded), app_settings.default_persona_id
            )
            llm_provider = create_llm_provider(app_settings)
        except (PersonaError, LLMProviderError) as exc:
            logger.error("startup failed: %s", exc)
            raise
        logger.info(
            "personas loaded",
            extra={
                "personas": ",".join(persona.ref for persona in loaded),
                "default_persona": resolver.default_persona_id,
            },
        )
        logger.info(
            "llm provider selected",
            extra={"provider": llm_provider.name, "model": app_settings.llm_model},
        )

        engine = create_db_engine(
            app_settings.database_url, app_settings.db_health_timeout_seconds
        )
        app.state.settings = app_settings
        app.state.persona_resolver = resolver
        app.state.llm_provider = llm_provider
        app.state.db_engine = engine
        app.state.db_session_factory = create_session_factory(engine)
        try:
            yield
        finally:
            engine.dispose()

    app = FastAPI(title="Engineering Judgement Coach", version=__version__, lifespan=lifespan)
    app.include_router(health.router)
    app.include_router(personas.router)

    @app.exception_handler(UnknownPersonaError)
    async def handle_unknown_persona(request: Request, exc: UnknownPersonaError) -> JSONResponse:
        return JSONResponse(status_code=status.HTTP_404_NOT_FOUND, content={"detail": str(exc)})

    return app


app = create_app()
```

- [ ] **Step 8: Run tests to verify they pass**

Run: `uv run pytest tests/integration -v`
Expected: all PASS.

If mypy later rejects the `exception_handler` signature (Starlette types the handler as taking `Exception`), change the parameter to `exc: Exception` and keep `str(exc)`; behaviour is identical because the handler is only registered for `UnknownPersonaError`.

- [ ] **Step 9: Verify the running app (manual)**

With Postgres up from Task 9:

```bash
uv run uvicorn backend.main:app --reload
```
Expected log lines include `personas loaded default_persona=python personas=java@1.0.0,python@1.0.0` and `llm provider selected model=fake-model provider=fake`.

In a second terminal:

```bash
curl -s localhost:8000/health
curl -s localhost:8000/personas
curl -s localhost:8000/personas/java | head -c 300; echo
curl -s localhost:8000/personas/python | head -c 300; echo
curl -s -o /dev/null -w "%{http_code}\n" localhost:8000/personas/go
```
Expected: `{"status":"ok","version":"0.1.0","database":"ok","personas_loaded":2}`; two summaries; Java and Python JSON definitions; `404`.

Stop Postgres (`docker-compose stop db`) and rerun `curl -s -w " %{http_code}\n" localhost:8000/health`. Expected: `"status":"degraded"` and `503`. Restart with `docker-compose start db`.

- [ ] **Step 10: Run all checks and commit**

```bash
uv run ruff check --fix . && uv run ruff format . && uv run mypy backend && uv run pytest
git add backend/api backend/main.py tests/integration
git commit -m "feat(api): add app factory, health endpoint and persona endpoints"
```

---

### Task 11: Documentation and final verification

**Files:**
- Create: `README.md`, `docs/ARCHITECTURE.md`, `docs/PERSONA_ARCHITECTURE.md`

**Interfaces:**
- Consumes: everything above (documents actual commands, settings and behaviour).

- [ ] **Step 1: Write `README.md`**

````markdown
# Engineering Judgement Coach

A model-neutral, AI-powered engineering learning and mentoring application. It helps engineers
keep hands-on skills sharp, strengthen fundamentals, learn new runtimes, and critically evaluate
AI-generated code. The goal is better thinkers and practitioners, not faster code producers.

Project guidance for humans and coding agents lives in [AGENTS.md](AGENTS.md).

## Status

**Milestone 1 — Foundation (v0.1.0).** The FastAPI backend starts locally, loads and validates
the Java and Python programming personas, resolves them over HTTP, and reports health including
database reachability. The LLM layer is a provider-neutral interface with a deterministic fake.
Learning sessions, mentoring and governance arrive in later milestones (see AGENTS.md §15).

## Prerequisites

- Python 3.11 or later
- [uv](https://docs.astral.sh/uv/)
- Docker with Compose (Docker Desktop, or Colima with `docker-compose`)

Commands below use `docker-compose`. If you have the Compose plugin, `docker compose` works the
same way.

## Quick start

```bash
uv sync                         # create .venv and install dependencies
cp .env.example .env            # local configuration (git-ignored)
colima start                    # only if you use Colima and it is not running
docker-compose up -d db         # start PostgreSQL 16
docker-compose ps               # wait until db shows (healthy)
uv run uvicorn backend.main:app --reload
```

The API listens on <http://localhost:8000>. Interactive docs: <http://localhost:8000/docs>.

## Verify

```bash
curl -s localhost:8000/health
# {"status":"ok","version":"0.1.0","database":"ok","personas_loaded":2}

curl -s localhost:8000/personas            # summaries of java and python
curl -s localhost:8000/personas/java       # full Java / JVM / Spring Boot definition
curl -s localhost:8000/personas/python     # full Python / CPython / FastAPI definition
curl -s localhost:8000/personas/go         # 404: Unknown persona 'go'. Available: java, python
```

`/health` returns `503` with `"status":"degraded"` when PostgreSQL is unreachable.

## Tests and checks

The test suite does not need a running database.

```bash
uv run pytest
uv run ruff check .
uv run ruff format --check .
uv run mypy backend
```

## Configuration

All settings come from environment variables or `.env` (see [.env.example](.env.example)).

| Variable | Default | Purpose |
|----------|---------|---------|
| `LOG_LEVEL` | `INFO` | `DEBUG`, `INFO`, `WARNING`, `ERROR` or `CRITICAL` |
| `DATABASE_URL` | `postgresql+psycopg://twin:twin@localhost:5432/twin` | SQLAlchemy URL |
| `PERSONAS_DIR` | `<repo>/personas` | Where persona folders are discovered |
| `DEFAULT_PERSONA_ID` | `python` | Persona used when none is requested; must exist |
| `LLM_PROVIDER` | `fake` | Only `fake` in Milestone 1 |
| `LLM_MODEL` | `fake-model` | Default model name passed to the provider |
| `DB_HEALTH_TIMEOUT_SECONDS` | `2` | Connect timeout for the health check ping |
| `POSTGRES_USER` / `POSTGRES_PASSWORD` / `POSTGRES_DB` / `POSTGRES_PORT` | `twin` / `twin` / `twin` / `5432` | Docker Compose database (local development only) |

## Project layout

```
backend/
  api/           HTTP routers and dependencies (no business logic)
  models/        Shared learning vocabulary (topics, learning modes, difficulty)
  personas/      Persona schema, loader, registry and resolver
  providers/     Provider-neutral LLM interface and the fake provider
  persistence/   SQLAlchemy engine, sessions and database ping
  config.py      Environment-driven settings
  main.py        Application factory
personas/        Persona definitions (data): java/, python/
tests/           Unit and integration tests
docs/            Architecture, persona architecture, design specs and plans
```

## Adding a persona

Create `personas/<id>/persona.yaml`. No code changes are needed. See
[docs/PERSONA_ARCHITECTURE.md](docs/PERSONA_ARCHITECTURE.md).

## Troubleshooting

- **Port 5432 already in use:** set `POSTGRES_PORT=5433` and
  `DATABASE_URL=postgresql+psycopg://twin:twin@localhost:5433/twin` in `.env`, then
  `docker-compose up -d db` again.
- **App exits at startup with a persona error:** the log names the file and the invalid field.
  Fix the YAML and restart.
- **`docker: 'compose' is not a docker command`:** use `docker-compose`.

## Known limitations

- No real LLM provider yet, and no streaming. Only the fake provider is available.
- No database tables or migrations; PostgreSQL is only pinged by `/health`.
- Curriculum topics are a fixed list in code until the curriculum becomes data.
- Only one version of each persona is loaded at a time.
- No authentication. This is a single-user, local proof of concept.

## Privacy and data

All personas and exercises are synthetic. Never commit employer code, confidential material,
API keys or credentials. `.env` is git-ignored.

## Documentation

- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md): modules, startup flow and decision log
- [docs/PERSONA_ARCHITECTURE.md](docs/PERSONA_ARCHITECTURE.md): persona schema and versioning
- [docs/superpowers/specs/](docs/superpowers/specs/): design specs
````

- [ ] **Step 2: Write `docs/ARCHITECTURE.md`**

````markdown
# Architecture

## Overview

Engineering Judgement Coach is a modular monolith: one FastAPI application and one PostgreSQL database,
with responsibilities separated by Python package. Shared workflows receive the active
programming persona as context; there is no per-language agent.

## Modules

| Module | Status | Responsibility |
|--------|--------|----------------|
| `backend/api` | Milestone 1 | HTTP routers and dependencies; translates domain errors to HTTP |
| `backend/personas` | Milestone 1 | Persona schema, YAML loader, registry, resolver |
| `backend/providers` | Milestone 1 | Provider-neutral LLM interface; fake provider |
| `backend/persistence` | Milestone 1 | Engine, session factory, database ping |
| `backend/models` | Milestone 1 | Shared learning vocabulary; domain models from Milestone 2 |
| `backend/config.py`, `logging_config.py`, `main.py` | Milestone 1 | Settings, logging, app factory |
| `backend/agents` | Planned (M2) | Shared AI workflow orchestration with the persona as context |
| `backend/learning` | Planned (M2) | Learning sessions, exercises, hints |
| `backend/assessment` | Planned (M2–M3) | Exercise evaluation, evidence-based competency |
| `backend/mentoring` | Planned (M4) | Mentoring conversations and reflections |
| `backend/governance` | Planned (M6) | Code review findings, kept separate from personal assessment |
| `personas/` | Data | Versioned persona definitions (YAML) |

### Dependency rules

- `api` depends on `personas`, `providers` and `persistence`, never the reverse.
- `personas` depends only on `models`; it knows nothing about HTTP, databases or LLMs.
- `providers` depends only on `config`. Vendor SDKs may only be imported inside a concrete
  provider module in `backend/providers/`.
- Endpoints and workflows obtain personas through `PersonaResolver`, never the registry directly.

## Startup flow

`create_app(settings)` configures logging, then its lifespan:

1. Loads every `personas/*/persona.yaml` and validates it (fail fast on any error).
2. Builds `PersonaRegistry` and `PersonaResolver` (fails if the default persona is missing).
3. Creates the LLM provider from `LLM_PROVIDER` (fails on unknown providers).
4. Creates a lazily connecting SQLAlchemy engine and session factory.
5. Stores these on `app.state`; disposes the engine on shutdown.

## Request flow: `GET /personas/{persona_id}`

1. FastAPI validates `persona_id` against the slug pattern (422 if malformed).
2. `PersonaResolver.resolve(persona_id)` looks it up in the registry.
3. The persona is returned as JSON, or `UnknownPersonaError` becomes a 404 listing the
   available ids.

## Persona switching and learning history

Persona resolution is stateless. Learning history (from Milestone 2) is keyed by engineer, with
`persona_id@version` recorded as an attribute of each session and event rather than as a
partition. Switching persona therefore never loses shared history.

## Decision log

| # | Decision | Rationale | Consequence |
|---|----------|-----------|-------------|
| D1 | Milestone 1 ships only a fake LLM provider | No keys or network until a workflow needs a model | First real adapter lands with the tutor (M2) |
| D2 | Persona files are YAML validated by Pydantic | Readable prose, clean diffs, strict validation | Adds PyYAML |
| D3 | One file per persona with semver `version` and `schema_version` | Git holds history; simple loading | Only one version loaded at a time |
| D4 | Postgres engine and ping only; no Alembic yet | Nothing to persist in M1 | Alembic and first tables arrive in M2 |
| D5 | Endpoints: `/health`, `/personas`, `/personas/{id}` | Done criterion is demonstrable with curl | — |
| D6 | Personas discovered from folders, fail-fast | Adding a persona needs no code changes | A broken file prevents startup |
| D7 | API runs on host; Compose runs Postgres only | Fast reload during development | API Dockerfile added when deploying |
| D8 | Curriculum topics, learning modes, difficulty are enums | Catch typos in persona files now | Becomes data when the curriculum lands |
| D9 | Assessment criteria carry `shared/language/runtime` scope | Encodes the competency distinction from the start | Competency model (M3) builds on it |
| D10 | Stateless persona resolution | Switching must not lose shared history | History is keyed by engineer, not persona |
````

- [ ] **Step 3: Write `docs/PERSONA_ARCHITECTURE.md`**

````markdown
# Persona Architecture

A programming persona describes one language, runtime and ecosystem. Personas are data, not
code: the shared learning engine receives the active persona as context. Adding a persona never
requires changing the engine.

## Location and discovery

Each persona lives in `personas/<id>/persona.yaml`. At startup every such file is loaded,
validated and registered. Any invalid file, duplicate id, or `id` that does not match its folder
name stops the application with an error naming the file.

## Schema (`schema_version: 1`)

Unknown keys are rejected everywhere. Strings must be non-empty.

| Field | Type | Notes |
|-------|------|-------|
| `schema_version` | `1` | File-format version (see below) |
| `id` | slug | `^[a-z][a-z0-9-]*$`, equal to the folder name |
| `version` | semver string | Quote it: `"1.0.0"` |
| `display_name`, `language`, `runtime`, `primary_framework`, `summary` | string | |
| `fundamentals`, `runtime_model`, `memory_management`, `concurrency_model`, `ecosystem`, `package_management`, `testing`, `debugging` | knowledge area | All eight required |
| `idioms` | list of `{name, description}` | At least one |
| `exercises` | list of exercise seeds | At least one; ids unique |
| `assessment_criteria` | list of criteria | At least one; ids unique |

**Knowledge area:** `summary` (string), `key_concepts` (at least one string), `tools` (optional
list of strings).

**Exercise seed:** `id` (slug), `title`, `topic`, `learning_mode`, `difficulty`, `prompt`.

- `topic`: `programming_fundamentals`, `data_structures_and_algorithms`,
  `oop_and_functional_programming`, `software_design_principles`,
  `clean_code_and_maintainability`, `testing_strategies`, `debugging_and_troubleshooting`,
  `database_fundamentals`, `api_design`, `system_design`, `distributed_systems`,
  `security_fundamentals`, `performance_and_reliability`, `engineering_judgement`,
  `agentic_engineering_practices`
- `learning_mode`: `learn`, `practice`, `reverse_engineer`, `challenge`, `compare`, `reflect`,
  `agent_orchestration`
- `difficulty`: `beginner`, `intermediate`, `advanced`

**Assessment criterion:** `id` (slug), `scope`, `description`. `scope` is one of:

- `shared`: transferable engineering competence (for example, reasoning about race conditions)
- `language`: specific to the language (for example, the equals/hashCode contract)
- `runtime`: specific to the runtime (for example, JIT warm-up or the GIL)

## Versioning

`version` follows semantic versioning for the persona's content:

- **Patch** (`1.0.1`): wording fixes and clarifications with no change in meaning.
- **Minor** (`1.1.0`): additive content, such as new exercises, criteria, concepts or tools.
- **Major** (`2.0.0`): removing or renaming exercises or criteria, or changing their meaning.
  Future learning records reference `persona_id@version`, so a major bump signals that old
  records refer to content that no longer exists in that form.

`schema_version` is the file format. It changes only when the schema in
`backend/personas/schema.py` changes incompatibly, at which point the loader decides which
schema versions it accepts.

Git holds the history of each persona file. Only the current version is loaded.

## Adding a persona

1. Copy an existing persona: `cp -r personas/python personas/go`.
2. Set `id: go` (must equal the folder name) and `version: "1.0.0"`.
3. Rewrite every section for the new language and runtime. Use synthetic exercises only.
4. Give each exercise and criterion a unique id (for example, `go-ex-001`, `go-ac-001`) and use
   all three criterion scopes.
5. Validate: `uv run pytest tests/unit/test_shipped_personas.py`.
6. Start the app and check `curl -s localhost:8000/personas/go`.

No Python code changes are required.
````

- [ ] **Step 4: Run the full verification**

```bash
uv run pytest -v
uv run ruff check .
uv run ruff format --check .
uv run mypy backend
```
Expected: all tests pass; ruff `All checks passed!` and no files would be reformatted; mypy `Success: no issues found`.

Then repeat Task 10 Step 9 (running app plus curl checks) to confirm the definition of done end to end.

- [ ] **Step 5: Commit**

```bash
git add README.md docs/ARCHITECTURE.md docs/PERSONA_ARCHITECTURE.md
git commit -m "docs: add README, architecture and persona architecture for Milestone 1"
```

---

## Definition of Done (from spec §13)

1. `docker-compose up -d db` starts PostgreSQL and its healthcheck passes. (Task 9)
2. `uv run uvicorn backend.main:app --reload` starts and logs both personas. (Task 10)
3. `curl localhost:8000/health` returns 200 with `"status": "ok"`. (Task 10)
4. `curl localhost:8000/personas/java` and `/personas/python` return full definitions. (Task 10)
5. Tests, ruff and mypy pass. (Every task; Task 11 Step 4)
6. README and both docs exist, including known limitations. (Task 11)
