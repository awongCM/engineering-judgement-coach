# Architecture

## Overview

AI Engineering Twin is a modular monolith: one FastAPI application and one PostgreSQL database,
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
