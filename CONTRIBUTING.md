# Contributing to Engineering Judgement Coach

Thanks for helping improve this project. Engineering Judgement Coach
(*Mentor, challenge and verify AI-assisted work so engineers stay sharp.*)
is a portable, model-neutral **Agent Skill** that mentors inside existing
coding-agent sessions. Contributions should make the skill easier to adopt,
adapt and trust — not turn it into a standalone application.

The technical skill id is `engineering-judgement-coach` under
`.agents/skills/engineering-judgement-coach/`.

By contributing, you agree that your contributions are licensed under the
[MIT License](LICENSE).

## Before you start

1. Read [`README.md`](README.md) for product intent and limitations.
2. Read [`REPOSITORY.md`](REPOSITORY.md) for repository working rules (especially useful
   if an coding agent is helping you).
3. Treat `.agents/skills/engineering-judgement-coach/SKILL.md` as the behavioural source of
   truth. Supporting depth lives in `references/`, `personas/` and `workflows/`.

## What kinds of contributions help most

- Clearer mentoring, governance or progressive-hint guidance in the skill.
- Better Java/Python persona accuracy (still as knowledge profiles, not agents).
- Stronger evaluation scenarios and rubrics under `evaluations/`.
- Accurate host adapter docs under `adapters/` (discovery, install, limitations).
- Typos, link fixes and documentation that reduces adoption friction.
- Plugin packaging notes that **reuse** the canonical skill without forking it.
  After editing `.agents/skills/engineering-judgement-coach/`, run
  `rsync -a --delete .agents/skills/engineering-judgement-coach/ plugins/engineering-judgement-coach/skills/engineering-judgement-coach/` so the Claude directory package stays current.

## What to avoid

- Introducing a backend, frontend, database, vector store or multi-agent
  orchestration framework without an explicit, discussed requirement.
- Duplicating or diverging copies of the skill under host-specific trees.
- Organisation-specific branding or confidential employer/customer material.
- Claiming host capabilities (hooks, continuous monitoring, marketplace APIs)
  that are not documented by the host.
- Large unrelated rewrites of `SKILL.md` in the same PR as a small fix.

## Repository map

| Path | Contribute here when… |
|------|------------------------|
| `.agents/skills/engineering-judgement-coach/` | Changing Coach behaviour or knowledge |
| `adapters/` | Explaining how a host discovers/exposes the skill |
| `evaluations/` | Adding or tightening behavioural scenarios |
| `docs/superpowers/` | Design/plan history for substantial changes |
| `README.md` / `REPOSITORY.md` | Adoption and contributor orientation |

## How to propose a change

1. Open an issue describing the problem or improvement (optional for tiny docs
   fixes; recommended for behaviour changes).
2. Fork the repository (or use a branch/worktree) and keep changes focused.
3. Prefer progressive disclosure: keep `SKILL.md` concise; put detail in
   supporting files and load them when relevant.
4. Update evaluations when you change mentoring or governance behaviour that
   scenarios should cover.
5. Open a pull request that explains **why** the change helps engineers using
   the Coach, not only what files moved.

### Pull request checklist

- [ ] Skill id is `engineering-judgement-coach` and lives under
      `.agents/skills/engineering-judgement-coach/`.
- [ ] YAML frontmatter on `SKILL.md` is valid; `name` matches the directory.
- [ ] All paths referenced from `SKILL.md` exist.
- [ ] Adapters do not contain a divergent copy of the skill body.
- [ ] No confidential or employer-specific content.
- [ ] README/adapters still match real host behaviour (or clearly mark unknowns).
- [ ] Relevant `evaluations/` scenarios updated when behaviour changes.

## Local verification

1. Open this repository in Cursor (or your target host).
2. Confirm `engineering-judgement-coach` is discoverable.
3. Invoke the skill and run at least one mentoring and one governance scenario
   from `evaluations/`.
4. For Claude Code or Codex changes, follow the matching file under `adapters/`
   and note what you actually tested.

## Adapting the skill for your team

You are free to fork and adapt under the MIT License. If you publish
improvements that remain generally useful (personas, scenarios, clearer
governance language), please consider contributing them upstream so the
community benefits.

When packaging for Cursor, Claude Code or Codex marketplaces, keep a **single
canonical skill body** and use host manifests/adapters only for discovery and
install — see `adapters/` and the project README.

## Code of conduct expectations

Be respectful, assume good intent, and keep discussion focused on engineering
outcomes. Harassment, personal attacks or bad-faith contributions are not
welcome. Maintainers may decline changes that conflict with the skill-first,
model-neutral mission.
