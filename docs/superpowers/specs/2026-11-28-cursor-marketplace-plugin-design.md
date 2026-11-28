# Cursor Marketplace plugin packaging — Design Spec

- **Status:** Approved approach A (awaiting implementation)
- **Date:** 2026-11-28
- **Depends on:** Embedded skill-first architecture; skill id `engineering-judgement-coach`
- **Canonical behaviour (unchanged):** `.agents/skills/engineering-judgement-coach/SKILL.md`

## Goal

Package this repository as a **single Cursor Plugin** so others can discover and
install Engineering Judgement Coach from the Cursor Marketplace, without forking
or duplicating the canonical skill tree.

## Non-goals

- Claude Code or Codex marketplace packaging (follow-on)
- Multi-plugin marketplace repository
- MCP servers, rules, hooks, agents, or commands in this plugin
- Behaviour changes to the Coach skill itself
- Standalone application scaffold

## Chosen approach (A)

Single Cursor Plugin at the repository root:

```text
engineering-judgement-coach/
├── .cursor-plugin/
│   └── plugin.json
├── skills/
│   └── engineering-judgement-coach/   # symlink → ../.agents/skills/engineering-judgement-coach
└── .agents/skills/engineering-judgement-coach/   # canonical skill body
```

### Manifest

`.cursor-plugin/plugin.json` fields:

| Field | Value |
|-------|--------|
| `name` | `engineering-judgement-coach` |
| `description` | Short marketplace blurb (mentor / challenge / verify AI-assisted work) |
| `version` | `0.1.0` (initial marketplace package) |
| `author` | `{ "name": "awongCM", "email": "awong.cm@gmail.com" }` |
| `homepage` / `repository` | GitHub repo URL |
| `license` | `MIT` |
| `keywords` | e.g. mentoring, engineering-judgement, skills, governance |
| `skills` | `./skills` (or omit and rely on default `skills/` discovery) |

No `..` or absolute paths in the manifest (Cursor submission rule).

### Skill exposure

- Keep authoring canonical under `.agents/skills/engineering-judgement-coach/`.
- Add `skills/engineering-judgement-coach` as a **symlink** to that tree so Cursor
  Plugin default discovery and marketplace packaging see a conventional `skills/`
  layout without a second copy of `SKILL.md` / references / personas / workflows.
- Do **not** maintain divergent content under `skills/`.

If symlink packaging proves problematic for Cursor's marketplace ingest on
Windows or during review, fall back to `"skills": ".agents/skills"` in the
manifest (still no content fork) and document that in the adapter.

## Docs updates (implementation)

- `adapters/cursor/README.md` — local plugin test (`~/.cursor/plugins/local`) and
  marketplace submit steps; keep existing project-skill discovery notes.
- `code_structure.md` — show `.cursor-plugin/` and `skills/` symlink.
- `README.md` — brief note that Cursor Marketplace install is the intended
  distribution path once listed (plus clone/open-repo fallback).

## Verification before submit

1. Copy or symlink this repo into `~/.cursor/plugins/local/engineering-judgement-coach`
   (or place only the plugin-shaped tree there per current Cursor docs).
2. Reload Cursor; confirm Customize shows plugin / skill
   `engineering-judgement-coach`.
3. Invoke `/engineering-judgement-coach` and run one mentoring scenario from
   `evaluations/`.
4. Push public GitHub `main` (or release branch) with the packaging files.
5. Submit repository URL at [cursor.com/marketplace/publish](https://cursor.com/marketplace/publish).

## Definition of done

- Valid `.cursor-plugin/plugin.json` at repo root.
- Skill discoverable via plugin `skills/` without duplicated skill body.
- Adapter/README/structure docs describe test + submit path.
- No Claude/Codex plugin manifests in this change.
- No Coach behaviour rewrite.

## Out of scope follow-ups

- Logo under `assets/` (optional, improves listing).
- Codex Agent Plugin ZIP / Claude `.claude-plugin` adapters.
- Team marketplace publish shortcut (Teams/Enterprise only).
