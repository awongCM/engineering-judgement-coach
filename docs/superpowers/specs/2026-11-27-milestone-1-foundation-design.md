# Milestone 1 — Foundation: Design Spec

> **SUPERSEDED (2026-11-28):** The product direction on `feature/embedded-engineering-twin`
> is an embedded Agent Skill, not a FastAPI application. See
> `docs/superpowers/specs/2026-11-28-embedded-engineering-twin-design.md`.
> This document is retained for history only.

- **Status:** Superseded — was Approved (brainstorming session, 2026-11-27)
- **Scope:** AGENTS.md §15 Milestone 1 / §16 First Implementation Task only (historical)
- **Canonical requirements (historical):** previous `AGENTS.md` application brief.

## 1. Goal

Deliver a runnable FastAPI modular-monolith foundation that:

- starts locally against a Docker Compose PostgreSQL instance,
- exposes a working health endpoint,
- loads, validates, registers and resolves the Java and Python programming personas,
- defines a provider-neutral LLM interface with a deterministic fake implementation,
- passes automated tests, lint and type checks.

### Out of scope for Milestone 1

- Real LLM provider adapters, streaming, prompt templates.
- Database tables, Alembic migrations, any domain entity persistence.
- Learning, mentoring, governance, assessment workflows.
- Curriculum content files, frontend, authentication.
- API Dockerfile (Compose runs PostgreSQL only).

## 2. Decisions

| # | Decision | Choice | Rationale |
|---|----------|--------|-----------|
| D1 | LLM scope | Interface + deterministic fake only | No keys or network in M1; real adapters arrive with the first caller (M2). |
| D2 | Persona file format | YAML, validated by Pydantic | Readable multi-line prose, clean diffs, comments allowed. |
| D3 | Persona versioning | One file per persona, required semver `version` plus integer `schema_version` | Git holds history; future sessions record `persona_id@version`. |
| D4 | PostgreSQL scope | Compose Postgres, env-driven `DATABASE_URL`, SQLAlchemy engine + session factory, DB ping in `/health` | Proves connectivity; Alembic and tables arrive with the first entity (M2). |
| D5 | Endpoints | `GET /health`, `GET /personas`, `GET /personas/{persona_id}` | Done criterion is demonstrable with `curl`. |
| D6 | Registration | Folder discovery (`personas/*/persona.yaml`), fail-fast validation | Adding a persona requires zero code changes. |
| D7 | Runtime | API runs on host via `uv run uvicorn --reload`; Compose runs Postgres only | Fast iteration; containerise the API when deployment is needed. |
| D8 | Curriculum topics, learning modes, difficulty | `StrEnum`s in `backend/models/learning.py` | Catches typos in persona files now; becomes data when curriculum lands. |
| D9 | Competency scope on assessment criteria | `scope: shared \| language \| runtime` | Encodes AGENTS.md §8 distinction from the first persona file. |
| D10 | Persona switching | Stateless resolution; no global "active persona" | Shared history will key on engineer, with persona as an attribute. |

## 3. Repository layout (created in M1)

```
engineering-judgement-coach/
├── pyproject.toml            # uv-managed, requires-python >=3.11
├── uv.lock
├── .env.example
├── .gitignore
├── docker-compose.yml        # service `db`: postgres:16, named volume, healthcheck
├── README.md
├── docs/
│   ├── ARCHITECTURE.md
│   └── PERSONA_ARCHITECTURE.md
├── backend/
│   ├── __init__.py
│   ├── main.py               # create_app(settings=None) + lifespan
│   ├── config.py             # Settings (pydantic-settings)
│   ├── logging_config.py
│   ├── api/
│   │   ├── dependencies.py   # get_persona_resolver, get_db_ping
│   │   ├── health.py
│   │   └── personas.py
│   ├── models/
│   │   └── learning.py       # CurriculumTopic, LearningMode, Difficulty
│   ├── personas/
│   │   ├── schema.py
│   │   ├── loader.py
│   │   ├── registry.py
│   │   ├── resolver.py
│   │   └── errors.py
│   ├── providers/
│   │   ├── base.py
│   │   ├── fake.py
│   │   └── factory.py
│   └── persistence/
│       └── database.py       # engine, session factory, ping
├── personas/
│   ├── java/persona.yaml
│   └── python/persona.yaml
└── tests/
    ├── persona_factory.py    # builds synthetic persona data and writes persona folders into tmp_path
    ├── unit/
    └── integration/
```

Modules listed in AGENTS.md §7 but unused in M1 (`agents/`, `learning/`, `mentoring/`, `governance/`, `assessment/`) are documented as planned in `docs/ARCHITECTURE.md` and created by the milestone that first needs them.

**Dependencies:** `fastapi`, `uvicorn[standard]`, `pydantic`, `pydantic-settings`, `sqlalchemy`, `psycopg[binary]`, `pyyaml`. Dev: `pytest`, `httpx`, `ruff`, `mypy`, `types-PyYAML`.

## 4. Persona schema

All models are Pydantic v2, `frozen=True`, `extra="forbid"`.

### 4.1 Shared enums (`backend/models/learning.py`)

- `CurriculumTopic`: `programming_fundamentals`, `data_structures_and_algorithms`, `oop_and_functional_programming`, `software_design_principles`, `clean_code_and_maintainability`, `testing_strategies`, `debugging_and_troubleshooting`, `database_fundamentals`, `api_design`, `system_design`, `distributed_systems`, `security_fundamentals`, `performance_and_reliability`, `engineering_judgement`, `agentic_engineering_practices`.
- `LearningMode`: `learn`, `practice`, `reverse_engineer`, `challenge`, `compare`, `reflect`, `agent_orchestration`.
- `Difficulty`: `beginner`, `intermediate`, `advanced`.

### 4.2 Models (`backend/personas/schema.py`)

- `KnowledgeArea`: `summary: str` (non-empty), `key_concepts: list[str]` (min 1, non-empty items), `tools: list[str] = []`.
- `Idiom`: `name: str`, `description: str`.
- `ExerciseSeed`: `id: str` (slug), `title: str`, `topic: CurriculumTopic`, `learning_mode: LearningMode`, `difficulty: Difficulty`, `prompt: str`.
- `CompetencyScope` (`StrEnum`): `shared`, `language`, `runtime`.
- `AssessmentCriterion`: `id: str` (slug), `scope: CompetencyScope`, `description: str`.
- `ProgrammingPersona`:
  - `schema_version: Literal[1]`
  - `id: str` — pattern `^[a-z][a-z0-9-]*$`
  - `version: str` — semver `MAJOR.MINOR.PATCH`
  - `display_name`, `language`, `runtime`, `primary_framework`, `summary: str`
  - `fundamentals`, `runtime_model`, `memory_management`, `concurrency_model`, `ecosystem`, `package_management`, `testing`, `debugging: KnowledgeArea`
  - `idioms: list[Idiom]` (min 1)
  - `exercises: list[ExerciseSeed]` (min 1, unique ids)
  - `assessment_criteria: list[AssessmentCriterion]` (min 1, unique ids)
- `PersonaSummary`: `id`, `version`, `display_name`, `language`, `runtime`, `primary_framework`, `summary`; built from `ProgrammingPersona`.

### 4.3 Starter content

Synthetic, concise content for `java` (Java / JVM (HotSpot) / Spring Boot) and `python` (Python / CPython / FastAPI), each with exactly three exercises (three different topics, at least two different learning modes) and five assessment criteria (each of the three scopes used at least once). Both start at `version: 1.0.0`. No employer material.

## 5. Loading, registry, resolver

### 5.1 Loader (`loader.py`)

`load_personas(directory: Path) -> list[ProgrammingPersona]`

- Scans `directory/*/persona.yaml` in sorted order.
- Raises `PersonaConfigError` (message includes file path and the validation detail) for: unreadable or malformed YAML, schema validation failure, folder name not equal to `id`, directory missing, or zero persona files found.

### 5.2 Registry (`registry.py`)

`PersonaRegistry(personas: Iterable[ProgrammingPersona])`

- Raises `DuplicatePersonaError` if two personas share an `id`.
- `get(persona_id) -> ProgrammingPersona`; raises `UnknownPersonaError` carrying the requested id and the available ids.
- `all() -> list[ProgrammingPersona]` sorted by id; `ids -> list[str]`; `__len__`.
- Immutable after construction.

### 5.3 Resolver (`resolver.py`)

`PersonaResolver(registry: PersonaRegistry, default_persona_id: str)`

- Construction raises `UnknownPersonaError` if the default is not registered.
- `resolve(persona_id: str | None = None) -> ProgrammingPersona`: explicit id if given, else the default.
- `available() -> list[PersonaSummary]`.
- Endpoints and future workflows depend on the resolver only. Milestone 2 adds an engineer-preference step between "explicit" and "default" without changing callers.

### 5.4 Errors (`errors.py`)

`PersonaError` (base) → `PersonaConfigError`, `DuplicatePersonaError`, `UnknownPersonaError`.

## 6. LLM provider interface

### 6.1 `providers/base.py`

- `LLMMessage`: `role: Literal["system", "user", "assistant"]`, `content: str`.
- `LLMRequest`: `messages: list[LLMMessage]` (min 1), `model: str | None = None`, `temperature: float = 0.2` (0.0–2.0), `max_tokens: int | None` (> 0).
- `TokenUsage`: `input_tokens: int`, `output_tokens: int`.
- `LLMResponse`: `content: str`, `model: str`, `provider: str`, `usage: TokenUsage | None = None`.
- `LLMProvider` (ABC): `name: str`; `async def complete(self, request: LLMRequest) -> LLMResponse`.
- `LLMProviderError(Exception)`.

### 6.2 `providers/fake.py`

`FakeLLMProvider(default_model: str, responses: Sequence[str] | None = None)`

- Returns scripted responses in order; when none are scripted (or the script is exhausted), returns a deterministic echo of the last user message.
- Records each request in `requests` for test assertions.
- Uses `request.model` when supplied, otherwise `default_model`.

### 6.3 `providers/factory.py`

`create_llm_provider(settings: Settings) -> LLMProvider` — `"fake"` is the only accepted value in M1; anything else raises `LLMProviderError` at startup.

## 7. Configuration

`backend/config.py` — `Settings(BaseSettings)`, reads environment and `.env`:

| Variable | Default | Notes |
|----------|---------|-------|
| `LOG_LEVEL` | `INFO` | |
| `DATABASE_URL` | `postgresql+psycopg://twin:twin@localhost:5432/twin` | Local dev credentials only |
| `PERSONAS_DIR` | `<repo>/personas` | Resolved from the package location (`Path(backend.__file__).parents[1] / "personas"`), so it works regardless of the working directory; override in tests |
| `DEFAULT_PERSONA_ID` | `python` | Must be registered |
| `LLM_PROVIDER` | `fake` | |
| `LLM_MODEL` | `fake-model` | |
| `DB_HEALTH_TIMEOUT_SECONDS` | `2` | Connect timeout for the health ping |

`.env` is git-ignored; `.env.example` is committed with placeholders.

`docker-compose.yml` defines one service, `db` (`postgres:16`), with `POSTGRES_USER`, `POSTGRES_PASSWORD` and `POSTGRES_DB` read from the environment and defaulting to `twin`, port `5432` published to localhost, a named volume, and a `pg_isready` healthcheck.

The application version (`0.1.0`) is defined once as `backend.__version__`, matched by `pyproject.toml`, and reported by `/health`.

## 8. Application startup and API

### 8.1 Startup (`main.py`)

`create_app(settings: Settings | None = None) -> FastAPI` with a lifespan that:

1. Loads settings and configures logging.
2. Loads personas, builds `PersonaRegistry` and `PersonaResolver`; logs `personas_loaded=java@1.0.0,python@1.0.0`.
3. Creates the LLM provider via the factory; logs the provider name and model.
4. Creates the SQLAlchemy engine (lazy connection) and session factory.
5. Stores these on `app.state`; disposes the engine on shutdown.

Any `PersonaError` or `LLMProviderError` aborts startup with a logged error. The module-level `app = create_app()` serves `uvicorn backend.main:app`.

### 8.2 Endpoints

| Method and path | Response | Errors |
|-----------------|----------|--------|
| `GET /health` | 200 `{"status": "ok", "version": "0.1.0", "database": "ok", "personas_loaded": 2}` | 503 with `"status": "degraded"`, `"database": "unavailable"` when the DB ping fails |
| `GET /personas` | 200 `list[PersonaSummary]` | — |
| `GET /personas/{persona_id}` | 200 `ProgrammingPersona` | 422 if `persona_id` fails the slug pattern; 404 `{"detail": "Unknown persona 'go'. Available: java, python"}` |

`UnknownPersonaError` maps to 404 through an exception handler. The DB ping (`SELECT 1`) catches `SQLAlchemyError` only and logs a warning.

## 9. Logging

Standard library `logging`, a single handler with a `key=value` line format (`ts level logger message key=value…`), level from `LOG_LEVEL`. Log persona loading, provider selection, startup failures and DB health failures. Uvicorn's access log covers request logging.

## 10. Testing

The suite needs no running PostgreSQL; API tests override the DB ping dependency.

**Unit**
- Schema: valid fixture passes; rejects missing knowledge area, unknown key, invalid semver, invalid slug, unknown topic/mode/difficulty/scope, duplicate exercise or criterion ids, unsupported `schema_version`.
- Loader: loads a fixture directory; rejects folder/id mismatch, malformed YAML, empty or missing directory; error messages include the file path.
- Registry: registers Java and Python; rejects duplicates; unknown id error lists available ids; listing is sorted.
- Resolver and switching: resolves `java`, `python`, and default when no id is given; java → python → java returns the correct persona each time with the registry unchanged; invalid default rejected at construction.
- Providers: fake returns scripted responses in order, then echoes; records requests; honours `request.model`; `LLMRequest` rejects empty messages; factory returns the fake and rejects unknown providers.
- Shipped content: the real `personas/` directory loads and contains at least `java` and `python` (so adding a persona never breaks this test), and both meet the starter-content counts in §4.3.

**Integration** (FastAPI `TestClient`)
- `/health` returns 200 with a passing ping and 503 with a failing ping.
- `/personas` lists both; `/personas/java` and `/personas/python` return full definitions; unknown id returns 404; malformed id returns 422.
- App startup fails when `PERSONAS_DIR` contains an invalid persona.

**Quality checks**
`uv run pytest`, `uv run ruff check .`, `uv run ruff format --check .`, `uv run mypy backend`.

## 11. Documentation

- `README.md`: prerequisites (Python 3.11+, uv, Docker with Compose; note `docker-compose` vs `docker compose`), setup, run, `curl` verification, tests and checks, layout, known limitations.
- `docs/ARCHITECTURE.md`: module map (current and planned), startup flow, decision log (D1–D10).
- `docs/PERSONA_ARCHITECTURE.md`: schema reference, semver rules (patch = wording; minor = additive content; major = removed or renamed fields or changed meaning), `schema_version` policy, step-by-step guide to adding a persona.

## 12. Known limitations (to be documented)

- No real LLM provider; no streaming.
- No database tables or migrations.
- Curriculum topics are a hard-coded enum.
- Only one version of each persona is loaded at a time.
- No authentication; single-user local PoC.

## 13. Definition of done

1. `docker-compose up -d db` starts PostgreSQL and its healthcheck passes.
2. `uv run uvicorn backend.main:app --reload` starts without errors and logs both personas.
3. `curl localhost:8000/health` returns 200 with `"status": "ok"`.
4. `curl localhost:8000/personas/java` and `curl localhost:8000/personas/python` return full definitions.
5. Tests, ruff and mypy pass.
6. README and both docs are written, including known limitations.
