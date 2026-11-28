# HHB AI Engineering Twin

Portable, model-neutral **embedded engineering mentoring skill** for AI coding
agents. It lives inside the engineer’s existing Cursor, Claude Code, Codex (or
compatible) conversation — it is **not** a standalone chat app or backend.

## Problem

Coding agents make it easy to ship changes without deepening engineering
judgement. Engineers need a twin that:

- challenges assumptions in the moment of work,
- teaches with progressive hints,
- reviews AI-generated code for material risk,
- coaches agentic delegation and verification,

…without replacing the coding agent or opening a second product UI.

## Why embedded?

Learning and governance are most useful **in the same session** as real design
and implementation decisions. A separate tutoring app splits context, weakens
transfer, and competes with the tools engineers already use.

The Twin **complements** the coding agent: the agent implements; the Twin
mentors, challenges, reviews, and teaches.

## Core capabilities

1. Engineering Mentor  
2. Learning Coach  
3. Engineering Governance  
4. Agentic Engineering Coach  

Modes: Observe · Challenge · Teach · Review · Reflect  

## Architecture

Skill-first, aligned with the [Agent Skills](https://agentskills.io/) convention:

```text
.agents/skills/engineering-twin/
├── SKILL.md                 # Operating manual (progressive disclosure)
├── references/              # Mentoring, judgement, governance, learning, agentic
├── personas/                # Java & Python knowledge profiles (not agents)
└── workflows/               # Planning → reflection playbooks
```

Host-specific notes live under `adapters/` and must not fork the skill content.
Evaluation scenarios under `evaluations/` support repeatable behaviour checks.

**This PoC intentionally has no backend, frontend, database, vector store, or
multi-agent orchestration framework.**

## Use in Cursor (initial host)

1. Open this repository as your Cursor workspace (or the
   `feature/embedded-engineering-twin` worktree).
2. Confirm **engineering-twin** appears under Customize → Skills
   (discovered from `.agents/skills/` per
   [Cursor Skills docs](https://cursor.com/docs/skills)).
3. In Agent chat, type `/engineering-twin` (or select it), or use it as a
   Custom Mode for a whole-session Twin stance.
4. Work normally with the coding agent; ask the Twin to challenge, teach,
   review, or reflect when useful.

Details: [`adapters/cursor/README.md`](adapters/cursor/README.md).

## Claude Code and Codex

Adapter docs explain discovery and how to expose the **same** canonical skill
(symlink where the host does not read `.agents/skills/`):

- [`adapters/claude-code/README.md`](adapters/claude-code/README.md)
- [`adapters/codex/README.md`](adapters/codex/README.md)

These hosts are documented from public skill conventions; this PoC does **not**
claim end-to-end testing in Claude Code or Codex unless you have verified them
locally.

## Evaluations

Run scenarios manually with the skill invoked:

- [`evaluations/mentoring/scenarios.md`](evaluations/mentoring/scenarios.md)
- [`evaluations/reasoning/scenarios.md`](evaluations/reasoning/scenarios.md)
- [`evaluations/governance/scenarios.md`](evaluations/governance/scenarios.md)

## Current PoC limitations

- No persistent competency profile or cross-session memory beyond the host chat.
- No automatic continuous monitoring — only what the host session provides.
- Behaviour quality depends on the host model following `SKILL.md`.
- Claude Code / Codex paths are adapter-documented, not guaranteed tested here.
- Older Cursor builds may need a symlink workaround for `.agents/skills` slash
  commands — see the Cursor adapter.

## Roadmap (future)

- Harden evaluation harness and scored rubrics.
- Optional thin persistence for reflections (still skill-first UX).
- Additional personas (TypeScript, Go, etc.).
- Stronger host adapters as official skill discovery converges.
- Curriculum packs loaded on demand — still not a standalone app.

## Contributing

See [`AGENTS.md`](AGENTS.md) for contributor instructions. Twin behaviour lives
in `.agents/skills/engineering-twin/`, not duplicated in `AGENTS.md`.
