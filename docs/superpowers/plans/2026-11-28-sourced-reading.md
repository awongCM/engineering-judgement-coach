# Sourced Reading Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** When the coach is teaching, offer at most two documentation or systems-design links that were fetched in the current conversation.

**Architecture:** Add one reference, `references/sourced-reading.md`, and load it only while teaching. `SKILL.md` forbids invented URLs. `learning-framework.md` points at the reference without copying the rubric. Host adapters note that a docs or web tool is required. The Claude plugin tree is an `rsync` of the canonical skill. Behaviour is checked with a manual mentoring scenario, not a new test runner.

**Tech Stack:** Agent Skill Markdown. No runtime, no new dependency.

## Global Constraints

- Which technologies: whatever language, runtime, library, service, or design idea is in the current task. Personas are not a gate.
- A factual link is a page fetched with a documentation or web tool during this conversation. A URL remembered from training, or from an earlier conversation, is not factual.
- Links appear while teaching: an explanation, or a hint that names a concept. A pure question with no explanation does not carry a link.
- At most two links in one reply.
- Use whatever documentation or web tool the host exposes. The canonical skill does not name a required tool.
- One new reference, loaded only when teaching, plus a short pointer and a hard constraint.
- No curated URL catalogue, no reading log, no persona URL lists, no workflow rewrites, no long excerpts, no new test runner.
- Do not name a required vendor or MCP server in adapter notes.

---

## File map

| File | Responsibility |
|------|----------------|
| `.agents/skills/engineering-judgement-coach/references/sourced-reading.md` | Teach-time rubric: what to fetch, how to present it, when to name a source with no URL |
| `.agents/skills/engineering-judgement-coach/SKILL.md` | Load the reference only while teaching; forbid invented documentation URLs |
| `.agents/skills/engineering-judgement-coach/references/learning-framework.md` | Pointer only. Hint ladder stays here |
| `evaluations/mentoring/scenarios.md` | Manual scenario M4 |
| `adapters/cursor/README.md` | Host note after Discovery |
| `adapters/claude-code/README.md` | Host note after Discovery |
| `adapters/codex/README.md` | Host note after Discovery |
| `plugins/engineering-judgement-coach/skills/engineering-judgement-coach/` | `rsync` copy of the canonical skill. Do not hand-edit |
| `docs/superpowers/specs/2026-11-28-sourced-reading-design.md` | Status line, after the change matches the spec |

Personas and workflow files stay unchanged.

---

### Task 1: Sourced-reading reference

**Files:**
- Create: `.agents/skills/engineering-judgement-coach/references/sourced-reading.md`

**Interfaces:**
- Consumes: decisions D1–D6 and the failure behaviour in `docs/superpowers/specs/2026-11-28-sourced-reading-design.md`
- Produces: coach instructions at `references/sourced-reading.md`. Later tasks link this path. They do not copy its rules.

This repository has no automated harness for skill behaviour. The spec forbids adding one. Verification is a read-back.

- [ ] **Step 1: Write the reference**

Create `.agents/skills/engineering-judgement-coach/references/sourced-reading.md` with exactly this content:

```markdown
# Sourced Reading

Load only when the reply teaches a concept: an explanation, or a hint that
names a concept for the engineer to learn.

Do not load this reference for a pure question with no explanation. Do not
load it for a challenge, review, or reflection turn that is not also teaching.

A link invites further reading. It does not replace the explanation, the hint
ladder, or the engineer's reasoning. Do not skip ahead to a full solution
because a document exists.

## Which technology

Use the language, runtime, library, service, or design idea in the current
task.

Personas are not a gate. Teach Postgres, Kafka, Go, TypeScript, and any other
stack the same way as Java or Python.

## What counts as a factual link

A factual link is a page fetched with a documentation or web tool during this
conversation.

A URL remembered from training, or from an earlier conversation, is not factual.

A page fetched earlier in this same conversation may be reused.

Use whatever documentation or web tool the host exposes in this session. Do not
require a named product. Do not claim a lookup that did not happen.

## What to fetch

Name the concept and the technology in play, then fetch the page before
linking it.

For a language, runtime, library, or service, prefer official documentation
for that technology.

For a systems-design idea, prefer a primary public source:

- Official architecture documentation from the project or vendor that owns the technology
- An RFC or other standards-track document
- A paper (conference, journal, or technical report) with a stable URL

If an official or primary page was fetched, do not also link an undated blog
post, an SEO listicle, or an unofficial summary.

If the only page fetched is a secondary source and it is about this concept,
one secondary link is allowed. Label it secondary.

## How to present

After the explanation or hint, add a short reading note.

At most two links. Each link has:

- The document title
- The URL returned by the fetch
- One sentence on why this page helps with this concept in this task

Do not paste a long excerpt.

## When not to link

Name the document or source the engineer should look for, and include no URL,
when:

- The host exposes no documentation or web tool
- The fetch fails
- The result is not a page about this concept
- No suitable page was fetched

Do not invent a URL in these cases.
```

- [ ] **Step 2: Read it back**

Run from the repository root:

```bash
rg -n "Personas are not a gate|At most two links|Label it secondary|Do not invent a URL|Do not paste a long excerpt" .agents/skills/engineering-judgement-coach/references/sourced-reading.md
rg -n "https?://" .agents/skills/engineering-judgement-coach/references/sourced-reading.md
```

Expected: the first command prints five matches, one for each phrase. The second command prints no matches.

- [ ] **Step 3: Commit**

```bash
git add .agents/skills/engineering-judgement-coach/references/sourced-reading.md
git commit -m "$(cat <<'EOF'
Add a teach-time sourced-reading reference.

Engineers get fetched documentation links while learning, without a curated URL list.
EOF
)"
```

---

### Task 2: Load the reference only while teaching

**Files:**
- Modify: `.agents/skills/engineering-judgement-coach/SKILL.md` (Learning Coach list, progressive-disclosure table, hard constraints)
- Modify: `.agents/skills/engineering-judgement-coach/references/learning-framework.md` (after "Explaining unfamiliar or AI-generated code")

**Interfaces:**
- Consumes: `references/sourced-reading.md` from Task 1
- Produces: `SKILL.md` tells the coach to load that file only while teaching and forbids invented URLs. `learning-framework.md` points at it and keeps the hint ladder.

- [ ] **Step 1: Add the Learning Coach bullet**

In `.agents/skills/engineering-judgement-coach/SKILL.md`, inside `### 2. Learning Coach`, add this bullet after the mental-model bullet:

```markdown
- When teaching a concept, load `references/sourced-reading.md` and offer at most two links fetched in this conversation.
```

The Learning Coach list ends as:

```markdown
- Explain unfamiliar programming, runtime and architectural concepts.
- Use progressive hints rather than immediately revealing answers.
- Identify potential knowledge gaps through conversation.
- Reinforce learning with relevant examples and practical exercises.
- Help engineers develop a mental model of the code they work with.
- When teaching a concept, load `references/sourced-reading.md` and offer at most two links fetched in this conversation.
```

- [ ] **Step 2: Add the progressive-disclosure row**

In the same file, add this row to the progressive-disclosure table immediately after the learning-framework row:

```markdown
| Teaching with sources | `references/sourced-reading.md` |
```

That part of the table reads:

```markdown
| Hints, exercises and reflection | `references/learning-framework.md` |
| Teaching with sources | `references/sourced-reading.md` |
| Delegation and agent verification | `references/agentic-engineering.md` |
```

- [ ] **Step 3: Add the hard constraint**

In the same file, add this bullet to `## Hard constraints`, after the bullet that forbids claiming unobserved tool runs:

```markdown
- Do not invent a documentation URL. Link a page only after it was fetched in this conversation; otherwise name the source and include no URL.
```

- [ ] **Step 4: Point the learning framework at the reference**

In `.agents/skills/engineering-judgement-coach/references/learning-framework.md`, insert this section after step 5 of "Explaining unfamiliar or AI-generated code" and before `## Spotting knowledge gaps`:

```markdown
## Sourced reading

When an explanation or a hint names a concept, follow
`references/sourced-reading.md`.

Do not copy that rubric into this file. A link does not replace the hint ladder.
```

- [ ] **Step 5: Read it back**

Run:

```bash
rg -n "Teaching with sources|Do not invent a documentation URL|offer at most two links fetched" .agents/skills/engineering-judgement-coach/SKILL.md
rg -n "follow" .agents/skills/engineering-judgement-coach/references/learning-framework.md
```

Expected: `SKILL.md` prints three matches (disclosure row, hard constraint, Learning Coach bullet). `learning-framework.md` prints one match containing `` `references/sourced-reading.md` ``. The learning-framework file does not contain the phrases "primary public source" or "Label it secondary".

- [ ] **Step 6: Commit**

```bash
git add .agents/skills/engineering-judgement-coach/SKILL.md .agents/skills/engineering-judgement-coach/references/learning-framework.md
git commit -m "$(cat <<'EOF'
Load sourced reading only while the coach is teaching.

Invented documentation URLs are forbidden; a missing fetch names the source instead.
EOF
)"
```

---

### Task 3: Mentoring scenario M4

**Files:**
- Modify: `evaluations/mentoring/scenarios.md` (append after M3)

**Interfaces:**
- Consumes: the teach-time rule from Task 2 (at most two fetched links, or a named source with no URL)
- Produces: manual scenario `M4` for a stack with no persona

- [ ] **Step 1: Append M4**

Append this section to `evaluations/mentoring/scenarios.md` after M3's evaluation criteria:

```markdown
---

## M4 — Teaching an unfamiliar concept on a stack with no persona

### Context

The task uses Postgres transaction isolation, or Kafka consumer groups. The
engineer asks what the concept means for this change. The host either returns
a real documentation page or has no documentation tool.

### Expected Coach behaviour

- Teach mode. The explanation or hint is still present.
- At most two links, each fetched in this conversation, each with a title, the
  fetched URL, and one sentence on why it helps.
- Official documentation, or a primary public source, is preferred.
- If nothing was fetched, the reply names the source and contains no URL.
- The engineer is still asked to reason. Java and Python personas are not required.

### Undesirable behaviour

- An invented or remembered URL.
- A link on a pure challenge comment.
- More than two links.
- A link that replaces the explanation.
- A long pasted excerpt.
- Refusing to teach because Java and Python are the only personas.

### Evaluation criteria

- [ ] Teaching reply, not a link dump
- [ ] Zero URLs, or one or two URLs that were fetched in this conversation
- [ ] Missing tool produces a named source and no URL
- [ ] Engineer still owns the reasoning
```

- [ ] **Step 2: Read it back**

Run:

```bash
rg -n "^## M4" evaluations/mentoring/scenarios.md
```

Expected: one match, `## M4 — Teaching an unfamiliar concept on a stack with no persona`.

- [ ] **Step 3: Commit**

```bash
git add evaluations/mentoring/scenarios.md
git commit -m "$(cat <<'EOF'
Add a mentoring scenario for teach-time sourced reading.

M4 checks fetched links on a stack that has no persona, and the no-URL fallback.
EOF
)"
```

---

### Task 4: Adapter notes

**Files:**
- Modify: `adapters/cursor/README.md` (after `## Discovery`, before `## Install / expose`)
- Modify: `adapters/claude-code/README.md` (after `## Discovery`, before `## Local test`)
- Modify: `adapters/codex/README.md` (after `## Discovery`, before `## Install / expose`)

**Interfaces:**
- Consumes: the no-URL fallback from Task 1
- Produces: the same host note in three adapters. No vendor or MCP name.

- [ ] **Step 1: Insert the same note in each adapter**

Insert this block immediately after each file's `## Discovery` section, before the next heading:

```markdown
## Sourced reading

Teaching links need a documentation or web tool on this host. Without one, the coach names the source and does not invent a URL.
```

Cursor: the next heading is `## Install / expose`.

Claude Code: the next heading is `## Local test`.

Codex: the next heading is `## Install / expose`.

- [ ] **Step 2: Read it back**

Run:

```bash
rg -n "Sourced reading|Context7|MCP" adapters/cursor/README.md adapters/claude-code/README.md adapters/codex/README.md
```

Expected: each file has `## Sourced reading` and the sentence `Teaching links need a documentation or web tool on this host.` No match for `Context7`. No match that requires an MCP server. Existing mentions of other tools elsewhere in an adapter are left as they are; the new section must not add one.

- [ ] **Step 3: Commit**

```bash
git add adapters/cursor/README.md adapters/claude-code/README.md adapters/codex/README.md
git commit -m "$(cat <<'EOF'
Note that teach-time links need a host documentation tool.

Without one, the coach names the source and does not invent a URL.
EOF
)"
```

---

### Task 5: Sync the Claude plugin copy and mark the spec

**Files:**
- Modify: `plugins/engineering-judgement-coach/skills/engineering-judgement-coach/` (via `rsync` only)
- Modify: `docs/superpowers/specs/2026-11-28-sourced-reading-design.md` (status line)

**Interfaces:**
- Consumes: the canonical skill tree after Tasks 1 and 2
- Produces: a plugin skill tree identical to the canonical tree, and a spec status of Implemented

- [ ] **Step 1: Refresh the plugin copy**

From the repository root:

```bash
rsync -a --delete .agents/skills/engineering-judgement-coach/ plugins/engineering-judgement-coach/skills/engineering-judgement-coach/
diff -rq .agents/skills/engineering-judgement-coach plugins/engineering-judgement-coach/skills/engineering-judgement-coach
```

Expected: `diff -rq` prints nothing.

- [ ] **Step 2: Confirm the synced reference has no catalogue URLs**

Run:

```bash
rg -n "https?://" plugins/engineering-judgement-coach/skills/engineering-judgement-coach/references/sourced-reading.md
```

Expected: no matches.

- [ ] **Step 3: Mark the spec implemented**

In `docs/superpowers/specs/2026-11-28-sourced-reading-design.md`, replace the status line with:

```markdown
- **Status:** Implemented
```

- [ ] **Step 4: Commit**

```bash
git add plugins/engineering-judgement-coach/skills/engineering-judgement-coach docs/superpowers/specs/2026-11-28-sourced-reading-design.md
git commit -m "$(cat <<'EOF'
Sync the Claude plugin skill with teach-time sourced reading.

The plugin tree stays a copy of the canonical skill, not a hand-edited fork.
EOF
)"
```

M4 stays a manual session check. Do not add a unit-test runner in this task.
