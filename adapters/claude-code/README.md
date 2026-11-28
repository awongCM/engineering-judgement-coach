# Claude Code adapter

Canonical skill path (do not fork content here):

`.agents/skills/engineering-judgement-coach/SKILL.md`

## Discovery

Claude Code discovers skills from **`.claude/skills/`** (project) and
`~/.claude/skills/` (user). It does **not** natively treat `.agents/skills/` as
its primary skills root (community and harness notes; confirm against current
[Claude Code skills docs](https://docs.anthropic.com/en/docs/claude-code/skills)).

Nested skill folders under category directories may not be discovered — skill
directories should be **direct children** of `.claude/skills/`.

## Install / expose (no divergent copy)

From the repository root, expose the canonical skill via symlink:

```bash
mkdir -p .claude/skills
ln -sfn ../../.agents/skills/engineering-judgement-coach .claude/skills/engineering-judgement-coach
```

Add `.claude/skills/engineering-judgement-coach` only as a symlink. Do not copy `SKILL.md`
or references into a second tree.

If your Claude Code build supports importing or reading `.agents/skills`, prefer
that mechanism and skip the symlink — verify against current official docs for
your installed version.

Reload skills if needed (`/reload-skills` where available) after creating the
symlink.

## Always-loaded vs discoverable

| Mechanism | Behaviour |
|-----------|-----------|
| Skill under `.claude/skills/` | Discoverable; invoke by name / skill UX for your version |
| `CLAUDE.md` / project instructions | Always-loaded guidance — keep Coach behaviour in the skill, not duplicated here |
| Hooks | Optional host feature; Coach PoC does not require hooks |

## Limitations

- Not tested end-to-end in Claude Code in this PoC unless you have run it locally.
- No claim of continuous session observation beyond Claude Code's own tooling.
- Symlink behaviour on Windows may require elevated privileges or junction
  alternatives — document your team convention if needed.
- Plugin-packaged skills follow Claude Code's plugin layout; this repo uses the
  open `.agents/skills` canonical tree plus a thin adapter.

## Verification

1. Symlink as above; open the repo in Claude Code.
2. Confirm `engineering-judgement-coach` appears in skills.
3. Invoke it during a coding task and ask for a governance review of a small diff.
4. Confirm it challenges or teaches without seizing implementation by default.
