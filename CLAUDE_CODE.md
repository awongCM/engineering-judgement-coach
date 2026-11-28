# Claude Code project notes

> Formerly `CLAUDE.md`. Renamed so this repository can pass Anthropic’s
> plugin-directory allowlist (which reserves the filename `CLAUDE.md`).
>
> For local Claude Code sessions that auto-load `CLAUDE.md`, create a
> gitignored symlink: `ln -sf CLAUDE_CODE.md CLAUDE.md`

Read and follow [`REPOSITORY.md`](REPOSITORY.md) for repository contribution rules.

Coach runtime behaviour is defined only in:

`.agents/skills/engineering-judgement-coach/SKILL.md`

To expose the skill in Claude Code, follow `adapters/claude-code/README.md`
(symlink into `.claude/skills/` — do not fork skill content).

Do not contradict the skill-first architecture or reintroduce a standalone
application scaffold without an explicit approved change.
