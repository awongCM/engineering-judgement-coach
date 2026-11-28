# Engineering Judgement Coach

Mentor, challenge and verify AI-assisted work so engineers stay sharp.

This Claude Code plugin installs the Engineering Judgement Coach skill. It
mentors inside your existing coding sessions: it challenges assumptions,
develops reasoning with progressive hints, reviews architecture and
implementation for material risks, and improves how you delegate and verify
coding-agent output. It complements the coding agent rather than replacing it.

## Install

From this repository's self-hosted marketplace:

```text
claude plugin marketplace add https://github.com/awongCM/engineering-judgement-coach
claude plugin install engineering-judgement-coach@engineering-judgement-coach-marketplace
```

Or load once for a session from a local checkout:

```text
claude --plugin-dir ./plugins/engineering-judgement-coach
```

## Use

After install, invoke the skill as
`/engineering-judgement-coach:engineering-judgement-coach`
(or select it from the plugin skills UI). Ask for mentoring on a plan, progressive
hints while learning unfamiliar code, or a governance review of a small diff.

## What this plugin contains

Only the Coach skill and supporting markdown knowledge (references, personas,
and workflows). There are no MCP servers, hooks, scripts, or network calls.

## License

MIT. See `LICENSE` in this folder.
