# Cursor adapter

Canonical skill path (do not fork content here):

`.agents/skills/engineering-judgement-coach/SKILL.md`

This repository is also packaged as a **Cursor Plugin** for Marketplace
distribution. The plugin exposes the same skill via
`skills/engineering-judgement-coach` → symlink to the canonical tree.
Manifest: [`.cursor-plugin/plugin.json`](../../.cursor-plugin/plugin.json).

## Discovery

### Project skill (open this repo as a workspace)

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

### Cursor Plugin / Marketplace

| Location | Scope |
|----------|-------|
| Installed Marketplace plugin | User or project (per install choice) |
| `~/.cursor/plugins/local/<plugin>/` | Local plugin development |

Plugin skills are discovered from `./skills` as declared in
`.cursor-plugin/plugin.json`. That directory must not hold a forked skill body.

## Sourced reading

Teaching links need a documentation or web tool on this host. Without one, the coach names the source and does not invent a URL.

## Install / expose

### From this repository (project skill)

1. Open this repository (or the feature worktree) as the Cursor workspace.
2. Confirm Customize → Skills lists **engineering-judgement-coach**.
3. In Agent chat, type `/` and select `engineering-judgement-coach`, or ask the agent to
   apply the Engineering Judgement Coach skill.
4. For a whole-session Coach stance, use the skill as a **Custom Mode**
   (Option+Enter / Alt+Enter per Cursor docs) so it stays attached beyond one
   message.

### As a local plugin (pre-Marketplace test)

Cursor loads plugins from `~/.cursor/plugins/local` when local plugin imports
are allowed. Symlinks that point **outside** that folder are skipped, so copy
the repository (or a checkout) into the local plugins directory rather than
symlinking from elsewhere:

```bash
# Example — adjust paths for your machine
cp -R /path/to/engineering-judgement-coach \
  ~/.cursor/plugins/local/engineering-judgement-coach
```

1. Confirm `.cursor-plugin/plugin.json` and `skills/engineering-judgement-coach`
   exist in the copied tree (symlink target must resolve inside the copy).
2. Reload Cursor (**Developer: Reload Window**).
3. Open Customize and confirm the plugin / skill **engineering-judgement-coach**.
4. Invoke `/engineering-judgement-coach` and run a mentoring scenario from
   `evaluations/`.

### From Cursor Marketplace (once listed)

1. Open Customize → search for **engineering-judgement-coach** (or browse the
   [Cursor Marketplace](https://cursor.com/marketplace)).
2. Install for user or project scope.
3. Invoke `/engineering-judgement-coach` as above.

## Publish to Cursor Marketplace

After local plugin verification:

1. Push the packaging files to the public GitHub repository
   (`awongCM/engineering-judgement-coach`).
2. Submit the repository URL at
   [cursor.com/marketplace/publish](https://cursor.com/marketplace/publish).
3. Wait for Cursor's manual review (open source; updates are re-reviewed).

Submission checklist (see [Plugins reference](https://cursor.com/docs/reference/plugins)):

- Valid `.cursor-plugin/plugin.json`
- Unique kebab-case `name`
- Clear `description`
- Skills with valid `SKILL.md` frontmatter
- Relative paths only (no `..`, no absolute paths)
- README documents usage
- Tested locally

If Marketplace ingest fails to follow the `skills/` symlink, set
`"skills": ".agents/skills"` in `.cursor-plugin/plugin.json` instead (still no
content fork) and re-test.

## Always-loaded vs discoverable

| Mechanism | Behaviour |
|-----------|-----------|
| Skill in `.agents/skills/` | Catalogued; agent may auto-invoke from description, or you invoke via `/` |
| Plugin skill via `./skills` | Same skill id after plugin install |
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
- Marketplace listing depends on Cursor review; clone/open-repo remains a valid
  install path until (and after) listing.

## Verification

1. Open Agent chat in this repo (or after local plugin install).
2. Run `/engineering-judgement-coach` (or select it from Skills).
3. Ask: "Challenge my plan before we implement" on a small design question.
4. Confirm the response mentors without immediately writing the full solution.
