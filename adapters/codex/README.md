# Codex adapter

Canonical skill path (do not fork content here):

`.agents/skills/engineering-judgement-coach/SKILL.md`

## Discovery

Per OpenAI Codex skill documentation, Codex scans `.agents/skills` from the
current working directory up to the repository root, plus user/admin locations
such as `~/.agents/skills`. Legacy `.codex/skills` paths may still load but
`.agents/skills` is the preferred portable location.

See: [Build skills (Codex / ChatGPT docs)](https://learn.chatgpt.com/docs/build-skills.md)
and the [Agent Skills](https://agentskills.io/) convention notes.

## Sourced reading

Teaching links need a documentation or web tool on this host. Without one, the coach names the source and does not invent a URL.

## Install / expose

1. Use this repository (skill already at `.agents/skills/engineering-judgement-coach`).
2. Launch Codex with CWD inside the repo (or a subdirectory).
3. Select or mention the `engineering-judgement-coach` skill via Codex's skill picker /
   `$` mention UX for your installed version.

No copy into `.codex/skills` is required when `.agents/skills` is present.

## Always-loaded vs discoverable

| Mechanism | Behaviour |
|-----------|-----------|
| `.agents/skills/engineering-judgement-coach` | Repo-scoped discoverable skill |
| Always-on instructions / REPOSITORY.md | Contributor/repo guidance — not a substitute for the Coach skill body |
| Admin/system skills | Outside this PoC |

## Limitations

- Not tested end-to-end in Codex in this PoC unless you have run it locally.
- Mid-session skill file watching depends on Codex version; restart if a new
  skill does not appear.
- The Coach cannot assert tool or file observations beyond what Codex provides in
  the session.
- Do not maintain a second divergent skill tree under `.codex/skills/`.

## Verification

1. From repo root, start Codex.
2. Confirm `engineering-judgement-coach` is listed.
3. Invoke it and ask for progressive hints on a small unfamiliar snippet.
4. Confirm hints escalate rather than dumping the full answer immediately.
