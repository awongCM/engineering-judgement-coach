# Engineering Judgement Coach — naming decision

- **Status:** Implemented on `feature/engineering-judgement-coach-naming`
- **Date:** 2026-11-28
- **Updated:** 2026-11-28 — skill id aligned with product name

## Decision

**Product display name:** Engineering Judgement Coach  
**Tagline:** Mentor, challenge and verify AI-assisted work so engineers stay sharp.  
**Technical skill id:** `engineering-judgement-coach`  
**Skill directory:** `.agents/skills/engineering-judgement-coach/`

## Rationale

"AI Engineering Twin" under-emphasised human judgement and could be read as a
second autonomous agent. The new name leads with judgement and coaching; the
tagline covers mentoring, verification of AI-assisted work, and staying sharp
alongside coding agents.

Aligning the skill id and directory with the product name keeps host discovery
(`/engineering-judgement-coach`), adapters and marketplace packaging consistent.
The previous technical id was `engineering-twin` under
`.agents/skills/engineering-twin/`.

## Non-changes

- No skill behaviour rewrite beyond naming/identity strings.
- Host adapters invoke `/engineering-judgement-coach`.

## Repository rename

GitHub repository renamed to `awongCM/engineering-judgement-coach`
(formerly `awongCM/ai-engineering-twin`). GitHub redirects the old URL.
Local checkout folder names may still vary by machine.
