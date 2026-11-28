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
│   ├── plugin.json          # Claude Code plugin manifest
│   └── marketplace.json     # Self-hosted Claude marketplace catalog
├── assets/
│   └── logo.svg             # Marketplace logotype (1:1 plate)
├── skills/
│   └── engineering-judgement-coach/   # symlink → ../.agents/skills/engineering-judgement-coach
├── .agents/
│   └── skills/
│       └── engineering-judgement-coach/
│           ├── SKILL.md
│           ├── references/
│           │   ├── mentoring-principles.md
│           │   ├── engineering-judgement.md
│           │   ├── code-governance.md
│           │   ├── learning-framework.md
│           │   └── agentic-engineering.md
│           ├── personas/
│           │   ├── java.md
│           │   └── python.md
│           └── workflows/
│               ├── planning.md
│               ├── implementation.md
│               ├── code-review.md
│               ├── debugging.md
│               ├── architecture.md
│               └── reflection.md
├── adapters/
│   ├── cursor/README.md
│   ├── claude-code/README.md
│   └── codex/README.md
├── evaluations/
│   ├── mentoring/scenarios.md
│   ├── reasoning/scenarios.md
│   └── governance/scenarios.md
└── docs/
    └── superpowers/
        ├── specs/
        └── plans/
```

Canonical skill content lives only under `.agents/skills/`. The `skills/`
symlink exists for Cursor and Claude Code plugin discovery and packaging.

No application runtime scaffold in this PoC.
