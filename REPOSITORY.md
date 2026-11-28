# REPOSITORY.md — Contributor instructions

> Formerly `AGENTS.md`. Renamed so this repository can pass Anthropic’s
> plugin-directory allowlist (which reserves the filename `AGENTS.md`).

Human-oriented contribution guide: [`CONTRIBUTING.md`](CONTRIBUTING.md).
License: [`LICENSE`](LICENSE) (MIT).

Canonical product behaviour for the Engineering Judgement Coach lives in:

`.agents/skills/engineering-judgement-coach/SKILL.md`

Do **not** duplicate the full Coach operating manual here. This file is for
humans and coding agents **contributing to this repository**.

## Product shape

- **Embedded skill-first PoC** — mentoring/governance inside coding-agent sessions.
- **Not** a standalone FastAPI/React application in this milestone.
- Do not introduce a backend, frontend, database, vector store, LangGraph, or
  multi-agent orchestration layer without an explicit, approved requirement.

## Repository layout

| Path | Purpose |
|------|---------|
| `.agents/skills/engineering-judgement-coach/` | Canonical Coach skill + references, personas, workflows |
| `adapters/` | Host-specific install/discovery notes (no forked skill bodies) |
| `evaluations/` | Manual behavioural scenarios and rubrics |
| `docs/superpowers/` | Design/plan history for agentic development workflows |

## Working rules

1. Keep `SKILL.md` concise; put depth in `references/`, `personas/`, `workflows/`.
2. Progressive disclosure — instructions should tell agents when to load files.
3. Personas are knowledge profiles, not autonomous agents.
4. One canonical skill tree; adapters may symlink, never diverge content.
5. Prefer smallest sufficient docs changes; no speculative frameworks.
6. Preserve human engineering agency: Coach mentors; coding agents implement.

## Conflicts with older docs

Earlier Milestone 1 materials described a FastAPI modular monolith foundation.
That application direction is **superseded** for this branch by the embedded
skill-first architecture. See:

- `docs/superpowers/specs/2026-11-28-embedded-engineering-twin-design.md`
- Supersession notes on older M1 design/plan files

## Validation before finishing a change

- YAML frontmatter on `SKILL.md` is valid; `name: engineering-judgement-coach` matches folder.
- All relative paths referenced from `SKILL.md` exist.
- No empty placeholder docs.
- No accidental application scaffold (`backend/`, `frontend/` app code, etc.).
- README matches what is actually in the tree.

## Local verification (Cursor)

1. Open this repo/worktree in Cursor.
2. Confirm skill discovery of `engineering-judgement-coach`.
3. Invoke `/engineering-judgement-coach` and run one mentoring + one governance scenario
   from `evaluations/`.
