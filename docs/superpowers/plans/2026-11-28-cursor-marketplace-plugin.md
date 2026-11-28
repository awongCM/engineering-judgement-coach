# Cursor Marketplace Plugin Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Package the repo as a single Cursor Plugin for Marketplace submission without forking the canonical skill.

**Architecture:** Add `.cursor-plugin/plugin.json` at repo root and expose the skill via `skills/engineering-judgement-coach` symlink to `.agents/skills/engineering-judgement-coach`. Update Cursor adapter and structure docs only.

**Tech Stack:** Cursor Plugin manifest JSON; git symlink; Markdown docs.

## Global Constraints

- Canonical skill body stays only under `.agents/skills/engineering-judgement-coach/`.
- No `..` or absolute paths in `plugin.json`.
- No Claude/Codex plugin manifests in this change.
- No Coach behaviour rewrite.
- Plugin `name`: `engineering-judgement-coach`; `version`: `0.1.0`.

---

## File map

| File | Responsibility |
|------|----------------|
| `.cursor-plugin/plugin.json` | Cursor Plugin marketplace manifest |
| `skills/engineering-judgement-coach` | Symlink to canonical skill directory |
| `adapters/cursor/README.md` | Local plugin test + submit steps |
| `code_structure.md` | Reflect new packaging paths |
| `README.md` | Brief Marketplace distribution note |
| Design spec status line | Mark implemented when done |

---

### Task 1: Plugin manifest + skills symlink

**Files:**
- Create: `.cursor-plugin/plugin.json`
- Create: `skills/engineering-judgement-coach` (symlink)

- [x] Create `.cursor-plugin/plugin.json` with name, description, version `0.1.0`, author, homepage, repository, license `MIT`, keywords, and `"skills": "./skills"`.
- [x] `mkdir -p skills && ln -sfn ../.agents/skills/engineering-judgement-coach skills/engineering-judgement-coach`
- [x] Verify symlink resolves to `SKILL.md` with `name: engineering-judgement-coach`.
- [ ] Commit: `feat: add Cursor Plugin packaging for Marketplace`

### Task 2: Docs for test and submit

**Files:**
- Modify: `adapters/cursor/README.md`
- Modify: `code_structure.md`
- Modify: `README.md`
- Modify: `docs/superpowers/specs/2026-11-28-cursor-marketplace-plugin-design.md` (status → Implemented)

- [x] Document project-skill vs plugin install, `~/.cursor/plugins/local` test, and submit URL.
- [x] Update tree diagrams for `.cursor-plugin/` and `skills/` symlink.
- [x] Add short Marketplace note to README Cursor section.
- [ ] Commit: `docs: document Cursor Marketplace plugin test and submit`

### Task 3: Local verification notes

- [x] Confirm `plugin.json` is valid JSON.
- [x] Confirm no duplicated skill files under `skills/` (symlink only).
- [ ] Leave human step: reload Cursor / test `/engineering-judgement-coach` / push / submit at cursor.com/marketplace/publish.
