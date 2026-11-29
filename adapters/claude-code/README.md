# Claude Code adapter

Canonical skill path (do not fork behaviour here):

`.agents/skills/engineering-judgement-coach/SKILL.md`

Claude **directory / marketplace** packaging lives in a clean plugin folder:

`plugins/engineering-judgement-coach/`

That folder contains a **regular copy** of the skill (no symlinks). Anthropic’s
directory validator rejects symbolic links and rejects many repo-root files
(Anthropic’s allowlist rejects `.mdc` and many script/binary types across the
repo for non-verified publishers). Submit with **Plugin path**
`plugins/engineering-judgement-coach`.

Sync after editing the canonical skill:

```bash
rsync -a --delete .agents/skills/engineering-judgement-coach/ plugins/engineering-judgement-coach/skills/engineering-judgement-coach/
```

## Discovery

### Project skill (open this repo as a workspace)

Claude Code discovers skills from **`.claude/skills/`** (project) and
`~/.claude/skills/` (user). From the repository root:

```bash
mkdir -p .claude/skills
ln -sfn ../../.agents/skills/engineering-judgement-coach .claude/skills/engineering-judgement-coach
```

Do not copy `SKILL.md` into a second divergent tree for local project use.

### Claude Code plugin

| Mechanism | Behaviour |
|-----------|-----------|
| `claude --plugin-dir ./plugins/engineering-judgement-coach` | Load plugin for one session |
| Own marketplace (`.claude-plugin/marketplace.json`) | Add repo, install by name |
| Anthropic directory | Install after listing; use plugin path on submit |

Plugin skills use a prefix, e.g.
`/engineering-judgement-coach:engineering-judgement-coach`.

## Sourced reading

Teaching links need a documentation or web tool on this host. Without one, the coach names the source and does not invent a URL.

## Local test

```bash
rsync -a --delete .agents/skills/engineering-judgement-coach/ plugins/engineering-judgement-coach/skills/engineering-judgement-coach/
claude plugin validate --strict ./plugins/engineering-judgement-coach
claude --plugin-dir ./plugins/engineering-judgement-coach
```

## Own marketplace install

```bash
claude plugin marketplace add https://github.com/awongCM/engineering-judgement-coach
claude plugin install engineering-judgement-coach@engineering-judgement-coach-marketplace
```

## Submit to Anthropic directory

1. Sync and push:
   ```bash
   rsync -a --delete .agents/skills/engineering-judgement-coach/ plugins/engineering-judgement-coach/skills/engineering-judgement-coach/
   git add plugins/engineering-judgement-coach
   # commit + push
   ```
2. Open [claude.ai/directory/manage](https://claude.ai/directory/manage) → Submit new → Plugin bundle.
3. Source fields:
   - **Repository:** `https://github.com/awongCM/engineering-judgement-coach`
   - **Plugin path:** `plugins/engineering-judgement-coach`
   - **Branch:** `main` (or leave default)
4. Click **Validate**. Fix any remaining findings, push, **Re-validate**.
5. Submit for review when blocking findings are clear.

Docs: [Pre-submission checklist](https://claude.com/docs/plugins/pre-submission-checklist) ·
[Submit](https://claude.com/docs/plugins/submit)

## Limitations

- The Claude package under `plugins/` is a distribution copy; edit the canonical
  skill under `.agents/skills/` and re-run the `rsync` sync before release.
- Project notes for Claude Code live in `CLAUDE_CODE.md` (not `CLAUDE.md`, which
  Anthropic’s directory allowlist reserves). For local auto-load:
  `ln -sf CLAUDE_CODE.md CLAUDE.md` (gitignored).
- Directory listing depends on Anthropic review.
- No continuous session observation beyond Claude Code’s own tooling.

## Verification

1. `claude plugin validate --strict ./plugins/engineering-judgement-coach`
2. `claude --plugin-dir ./plugins/engineering-judgement-coach`
3. Invoke the skill; ask for a small governance review.
4. Confirm mentoring without seizing implementation by default.
