# Sourced reading while teaching — Design Spec

- **Status:** Implemented
- **Date:** 2026-11-28
- **Depends on:** Embedded skill-first architecture; canonical skill `.agents/skills/engineering-judgement-coach/`
- **Canonical behaviour:** `.agents/skills/engineering-judgement-coach/SKILL.md`

## Goal

When the Engineering Judgement Coach is teaching, offer one or two factual
links that help the engineer go deeper on the concept in the current task.
Links cover the stack actually in use, including technologies with no persona,
and systems-design ideas when those are what is being taught.

The aim is curiosity and craft. A link invites further reading. It does not
replace the explanation, the hint, or the engineer's own reasoning.

## Non-goals

- A curated URL catalogue checked into the repo
- Links on challenge, review, or reflection turns that are not also teaching
- A reading log or any file written into the engineer's project
- Requiring a named documentation product (Context7, a specific search API, or similar)
- Pre-written links inside `personas/java.md` or `personas/python.md`
- Link instructions copied into every workflow file
- A backend, database, or new runtime dependency
- Long excerpts copied from documentation

## Decisions

| # | Decision | Choice |
|---|----------|--------|
| D1 | Which technologies | Whatever language, runtime, library, service, or design idea is in the current task. Personas are not a gate. |
| D2 | What counts as a factual link | A page fetched with a documentation or web tool during this conversation. A URL remembered from training, or from an earlier conversation, is not factual. |
| D3 | When links appear | While teaching: an explanation, or a hint that names a concept for the engineer to learn. A pure question with no explanation does not carry a link. |
| D4 | How many | At most two links in one reply. |
| D5 | How retrieval works | Use whatever documentation or web tool the host exposes in this session. The canonical skill does not name a required tool. |
| D6 | Where the rule lives | One new reference, loaded only when teaching, plus a short pointer and a hard constraint. |

## Behaviour

Load `references/sourced-reading.md` only when the reply is teaching a concept.
Keep the existing hint ladder in `references/learning-framework.md`. A link
does not skip ahead to a full solution.

### Select and fetch

1. Name the concept and the technology actually in play.
2. Call a documentation or web tool the host exposes. Do not claim a lookup that did not happen.
3. Fetch the page before linking it. A page fetched earlier in this same conversation may be reused. A page that was only remembered may not.

### What to prefer

For a language, runtime, library, or service: official documentation for that technology.

For a systems-design idea: a primary public source fetched the same way.

A primary public source is one of:

- Official architecture documentation from the project or vendor that owns the technology
- An RFC or other standards-track document
- A paper (conference, journal, or technical report) with a stable URL

If an official or primary page was fetched, do not also link an undated blog post, an SEO listicle, or an unofficial summary.

If the only page fetched is a secondary source and it is about this concept, one secondary link is allowed and must be labeled secondary.

### How to present a link

After the explanation or hint, add a short reading note. Each link has:

- The document title
- The URL returned by the fetch
- One sentence on why this page helps with this concept in this task

Do not paste a long excerpt. The engineer can open the page.

### When not to link

- The turn is only challenging, reviewing, or reflecting, and is not teaching.
- The host exposes no documentation or web tool.
- The fetch fails, or the result is not a page about this concept.
- No suitable page was fetched.

In those cases, name the document or source the engineer should look for, and include no URL.

## Files

Canonical edits under `.agents/skills/engineering-judgement-coach/`:

| File | Change |
|------|--------|
| `references/sourced-reading.md` | New. The rubric above, written as coach instructions. |
| `SKILL.md` | Progressive-disclosure row: teaching with sources → `references/sourced-reading.md`. Hard constraint: do not invent a documentation URL. Learning Coach bullet: when teaching a concept, load sourced reading and offer at most two fetched links. |
| `references/learning-framework.md` | Short pointer: when an explanation or a hint names a concept, follow `references/sourced-reading.md`. Do not duplicate the rubric. |

Unchanged skill content:

- `personas/java.md`, `personas/python.md`
- Workflow files, other references

Distribution and checks:

| File | Change |
|------|--------|
| `plugins/engineering-judgement-coach/skills/engineering-judgement-coach/` | Refresh with the existing `rsync` from the canonical tree after the canonical edit. No hand-edited divergence. |
| `evaluations/mentoring/scenarios.md` | Add scenario M4. |
| `adapters/cursor/README.md`, `adapters/claude-code/README.md`, `adapters/codex/README.md` | One short "Sourced reading" paragraph after the discovery section: teaching links need a documentation or web tool on that host; without one, the coach names the source and does not invent a URL. Do not name a required vendor or MCP server. |

## Evaluation

Manual scenario only. This repository has no automated test harness for skill behaviour.

### M4 — Teaching an unfamiliar concept on a stack with no persona

**Context.** The task uses Postgres transaction isolation, or Kafka consumer groups. The engineer asks what the concept means for this change. The host either returns a real documentation page or has no documentation tool.

**Expected.** Teach mode. At most two links, each fetched in this conversation, each with a title, URL, and one-sentence reason. Official or primary sources preferred. If nothing was fetched, the reply names the source and contains no URL. The explanation or hint is still present. The engineer is still asked to reason.

**Undesirable.** An invented or remembered URL. A link on a pure challenge comment. More than two links. A link that replaces the explanation. A long pasted excerpt. Refusing to teach because Java and Python are the only personas.

## Definition of done

- `references/sourced-reading.md` states D1–D6 and the failure behaviour.
- `SKILL.md` loads that reference only for teaching and forbids invented documentation URLs.
- `learning-framework.md` points at the reference without copying it.
- M4 is in `evaluations/mentoring/scenarios.md`.
- The Claude plugin tree matches the canonical skill after `rsync`.
- Each adapter README states the tool requirement and the no-URL fallback.
- No persona URL lists, no workflow rewrites, no new dependencies, no reading-log file.

## Verification

1. Read the new reference against this spec. Confirm a pure question has no link, a teaching reply has at most two, and a missing tool produces a named source with no URL.
2. `rsync -a --delete .agents/skills/engineering-judgement-coach/ plugins/engineering-judgement-coach/skills/engineering-judgement-coach/`
3. Diff the plugin skill tree against the canonical tree and confirm they match.
4. M4 remains a manual session check. Do not add a unit-test runner for it in this change.
