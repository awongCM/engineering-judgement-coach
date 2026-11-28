# Embedded Engineering Judgement Coach — Design Spec

- **Status:** Implemented as PoC on `feature/embedded-engineering-twin`
- **Supersedes:** FastAPI Milestone 1 application foundation direction for this product slice
- **Canonical behaviour:** `.agents/skills/engineering-judgement-coach/SKILL.md`

## Goal

Deliver a portable Agent Skills package that mentors, teaches, governs, and
coaches agentic engineering **inside** existing coding-agent sessions.

## Non-goals

- Standalone UI/chat application
- Backend, database, vector store, multi-agent orchestration frameworks
- Continuous monitoring claims beyond host capabilities

## Architecture

- Single canonical skill under `.agents/skills/engineering-judgement-coach/`
- Progressive disclosure via `references/`, `personas/`, `workflows/`
- Thin host adapters that document discovery/install without forking content
- Manual evaluation scenarios for mentoring, reasoning, and governance

## Interaction model

Modes: Observe, Challenge, Teach, Review, Reflect — selected by judgement;
intervention quality rules favour silence when nothing material is at stake.

## Personas

Java/JVM/Spring Boot and Python/CPython/FastAPI as knowledge profiles only.

## Definition of done (PoC)

Documented in the implementation brief and `REPOSITORY.md` validation checklist;
Cursor discovery and explicit invocation are the primary host verification path.
