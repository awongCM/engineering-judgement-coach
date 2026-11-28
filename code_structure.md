# Repository structure

```text
engineering-judgement-coach/
├── README.md
├── AGENTS.md
├── CLAUDE.md
├── code_structure.md
├── .cursor-plugin/
│   └── plugin.json          # Cursor Plugin marketplace manifest
├── .claude-plugin/
│   └── marketplace.json     # Claude marketplace catalog → plugins/…
├── plugins/
│   └── engineering-judgement-coach/   # Claude directory plugin (no symlinks)
│       ├── .claude-plugin/plugin.json
│       ├── README.md
│       ├── LICENSE
│       └── skills/engineering-judgement-coach/   # synced copy of canonical skill
├── assets/
│   └── logo.svg             # Cursor Marketplace logotype (1:1 plate)
├── skills/
│   └── engineering-judgement-coach/   # symlink → ../.agents/skills/… (Cursor)
├── .agents/
│   └── skills/
│       └── engineering-judgement-coach/   # canonical skill body
│           ├── SKILL.md
│           ├── references/
│           ├── personas/
│           └── workflows/
├── adapters/
│   ├── cursor/README.md
│   ├── claude-code/README.md
│   └── codex/README.md
├── scripts/
│   └── sync-claude-plugin.sh
├── evaluations/
│   ├── mentoring/scenarios.md
│   ├── reasoning/scenarios.md
│   └── governance/scenarios.md
└── docs/
    └── superpowers/
        ├── specs/
        └── plans/
```

Canonical skill content lives under `.agents/skills/`. Cursor packaging uses the
`skills/` symlink. Claude directory packaging uses a synced regular-file copy
under `plugins/engineering-judgement-coach/` (required: no symlinks; submit that
folder path only).

No application runtime scaffold in this PoC.
