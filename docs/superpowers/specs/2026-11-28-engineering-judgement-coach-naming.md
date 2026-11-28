# Engineering Judgement Coach — naming decision

- **Status:** Implemented on `feature/engineering-judgement-coach-naming`
- **Date:** 2026-11-28

## Decision

**Product display name:** Engineering Judgement Coach  
**Tagline:** Mentor, challenge and verify AI-assisted work so engineers stay sharp.  
**Technical skill id (unchanged):** `engineering-twin`  
**Skill directory (unchanged):** `.agents/skills/engineering-twin/`

## Rationale

"AI Engineering Twin" under-emphasised human judgement and could be read as a
second autonomous agent. The new name leads with judgement and coaching; the
tagline covers mentoring, verification of AI-assisted work, and staying sharp
alongside coding agents.

## Non-changes

- No skill behaviour rewrite beyond naming/identity strings.
- Host adapters continue to invoke `/engineering-twin`.

## Repository rename

GitHub repository renamed to `awongCM/engineering-judgement-coach`
(formerly `awongCM/ai-engineering-twin`). GitHub redirects the old URL.
Local checkout folder names may still vary by machine.
