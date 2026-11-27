# HHB AI Engineering Twin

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
