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
