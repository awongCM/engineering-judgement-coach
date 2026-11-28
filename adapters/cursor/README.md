# Cursor adapter

Canonical skill path (do not fork content here):

`.agents/skills/engineering-judgement-coach/SKILL.md`

## Discovery

Per [Cursor Agent Skills docs](https://cursor.com/docs/skills), Cursor discovers
project skills from:

| Location | Scope |
|----------|-------|
| `.agents/skills/` | Project |
| `.cursor/skills/` | Project |
| `~/.agents/skills/` | User (local) |
| `~/.cursor/skills/` | User (local) |

Cursor also loads `.claude/skills/` and `.codex/skills/` for compatibility.

This repository keeps a **single** skill tree under `.agents/skills/`. Do not
maintain a divergent copy under `.cursor/skills/` unless you need a temporary
compatibility workaround (symlink the same directory if required).

## Install / expose

1. Open this repository (or the feature worktree) as the Cursor workspace.
2. Confirm Customize → Skills lists **engineering-judgement-coach**.
3. In Agent chat, type `/` and select `engineering-judgement-coach`, or ask the agent to
   apply the Engineering Judgement Coach skill.
4. For a whole-session Coach stance, use the skill as a **Custom Mode**
   (Option+Enter / Alt+Enter per Cursor docs) so it stays attached beyond one
   message.

## Always-loaded vs discoverable

| Mechanism | Behaviour |
|-----------|-----------|
| Skill in `.agents/skills/` | Catalogued; agent may auto-invoke from description, or you invoke via `/` |
| `disable-model-invocation: true` | Explicit `/` only (not set on this skill by default) |
| Cursor Rules (`alwaysApply`) | Always in context — **not** used for Coach behaviour; Coach is a skill |
| Custom Mode backed by skill | Keeps skill active for the session |

## Limitations (do not invent capabilities)

- Invoking via `/` attaches the skill to a message; persistent session behaviour
  depends on Custom Mode or continued explicit use — see Cursor docs.
- The Coach cannot claim continuous monitoring of tool execution beyond what the
  host session exposes.
- Some Cursor versions historically had uneven `.agents/skills` slash-command
  behaviour; if `/engineering-judgement-coach` does not appear, update Cursor or symlink
  `.cursor/skills/engineering-judgement-coach` → `../../.agents/skills/engineering-judgement-coach`
  without duplicating files. Prefer verifying against current
  [cursor.com/docs/skills](https://cursor.com/docs/skills).
- Cloud Agents: project skills in-repo are available with the checkout; personal
  `~/.agents/skills` sync rules differ — see Cursor docs on Sync Skills.

## Verification

1. Open Agent chat in this repo.
2. Run `/engineering-judgement-coach` (or select it from Skills).
3. Ask: "Challenge my plan before we implement" on a small design question.
4. Confirm the response mentors without immediately writing the full solution.
