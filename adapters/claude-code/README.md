# Claude Code adapter

Canonical skill path (do not fork content here):

`.agents/skills/engineering-judgement-coach/SKILL.md`

This repository is packaged as a **Claude Code plugin** for marketplace
distribution. Manifests live under
[`.claude-plugin/`](../../.claude-plugin/). The plugin exposes the same skill
via `skills/engineering-judgement-coach` → symlink to the canonical tree
(shared with the Cursor plugin layout).

## Discovery

### Project skill (open this repo as a workspace)

Claude Code discovers skills from **`.claude/skills/`** (project) and
`~/.claude/skills/` (user). It does **not** natively treat `.agents/skills/` as
its primary skills root (confirm against current
[Claude Code skills docs](https://docs.anthropic.com/en/docs/claude-code/skills)).

Nested skill folders under category directories may not be discovered — skill
directories should be **direct children** of `.claude/skills/`.

### Claude Code plugin / marketplace

| Mechanism | Behaviour |
|-----------|-----------|
| `claude --plugin-dir .` | Load this repo as a plugin for one session |
| Own marketplace (`.claude-plugin/marketplace.json`) | Users add the repo/marketplace, then install by name |
| Anthropic directory | Install from claude.ai / Cowork after listing; syncs into Claude Code |

Plugin skills are invoked with a plugin prefix, e.g.
`/engineering-judgement-coach:engineering-judgement-coach`.

## Install / expose

### From this repository (project skill symlink)

```bash
mkdir -p .claude/skills
ln -sfn ../../.agents/skills/engineering-judgement-coach .claude/skills/engineering-judgement-coach
```

Add `.claude/skills/engineering-judgement-coach` only as a symlink. Do not copy
`SKILL.md` or references into a second tree.

Reload skills if needed (`/reload-skills` where available) after creating the
symlink.

### As a local plugin (pre-publish test)

From the repository root:

```bash
claude plugin validate --strict .
claude --plugin-dir .
```

In the session, invoke `/engineering-judgement-coach:engineering-judgement-coach`
(or select the skill from the plugin UX for your version).

### From this repo as a marketplace

```bash
claude plugin marketplace add https://github.com/awongCM/engineering-judgement-coach
# or, while developing locally:
claude plugin marketplace add .

claude plugin install engineering-judgement-coach@engineering-judgement-coach-marketplace
```

### From Anthropic's directory (once listed)

1. Add/install from [claude.ai/directory](https://claude.ai/directory) or Cowork.
2. The plugin syncs into Claude Code sessions for that account.

## Publish

### Own marketplace (immediate)

1. Push packaging files to the public GitHub repository.
2. Share:
   ```bash
   claude plugin marketplace add https://github.com/awongCM/engineering-judgement-coach
   claude plugin install engineering-judgement-coach@engineering-judgement-coach-marketplace
   ```

### Anthropic directory

1. Validate: `claude plugin validate --strict .`
2. Test with `claude --plugin-dir .` and one mentoring / governance scenario.
3. Connect GitHub at [claude.ai/directory/manage](https://claude.ai/directory/manage).
4. Submit as a plugin bundle (repo public before go-live).
5. Docs: [Publish](https://code.claude.com/docs/en/plugins/publish) ·
   [Submit](https://claude.com/docs/plugins/submit)

Bump `version` in `.claude-plugin/plugin.json` when you want installers to pick
up a new release (or omit version and rely on git SHA for git-hosted marketplaces).

## Always-loaded vs discoverable

| Mechanism | Behaviour |
|-----------|-----------|
| Skill under `.claude/skills/` | Discoverable; invoke by name / skill UX |
| Plugin skill under `./skills` | Discoverable after plugin install; prefixed command |
| `CLAUDE.md` / project instructions | Always-loaded guidance — keep Coach behaviour in the skill, not duplicated here |
| Hooks | Optional host feature; Coach PoC does not require hooks |

## Limitations

- Not tested end-to-end in Claude Code in this PoC unless you have run it locally.
- No claim of continuous session observation beyond Claude Code's own tooling.
- Symlink behaviour on Windows may require elevated privileges or junction
  alternatives — document your team convention if needed.
- Anthropic directory listing depends on review; own marketplace works as soon as
  the repo is reachable.

## Verification

1. `claude plugin validate --strict .`
2. `claude --plugin-dir .` from repo root.
3. Confirm the plugin skill appears; invoke it.
4. Ask for a governance review of a small diff.
5. Confirm it challenges or teaches without seizing implementation by default.
