# Engineering Judgement Coach

**Mentor, challenge and verify AI-assisted work so engineers stay sharp.**

Portable, model-neutral **embedded engineering mentoring skill** for AI coding agents.

The Engineering Judgement Coach lives inside the engineer's existing Cursor, Claude Code, Codex or compatible coding-agent conversation.

It is **not** a standalone chat application or backend.

Its purpose is to help engineers preserve, strengthen and continuously develop their engineering judgement while working alongside AI coding agents.

> **Repository:** [awongCM/engineering-judgement-coach](https://github.com/awongCM/engineering-judgement-coach)  
> **Technical skill id:** `engineering-judgement-coach`  
> **Skill path:** `.agents/skills/engineering-judgement-coach/`  
> Product display name and skill identifier match so host discovery, adapters and packaging stay aligned.

## Problem

AI coding agents make it easier to produce and ship code. However, generating code faster does not necessarily mean engineers are developing deeper technical understanding or stronger engineering judgement.

Engineers need a companion that:

- Challenges assumptions during real engineering work.
- Develops reasoning through progressive hints and meaningful questions.
- Helps engineers understand AI-generated code.
- Reviews architecture and implementation for material risks.
- Coaches effective delegation and verification of coding-agent output.
- Encourages reflection and continuous technical development.

The goal is to preserve and strengthen human engineering judgement as AI agents increasingly take responsibility for code production.

## Why embedded?

Learning and governance are most useful **in the same session** as real design and implementation decisions.

A separate tutoring application splits context, weakens the connection between learning and practical engineering work, and competes with tools engineers already use.

The Engineering Judgement Coach complements the coding agent:

- The coding agent helps implement.
- The Engineering Judgement Coach mentors, challenges, reviews and teaches.
- The engineer remains accountable for understanding and verifying the outcome.

The intended experience is an engineering companion that accompanies normal agentic coding workflows without becoming an intrusive assistant.

## Core capabilities

1. **Engineering Mentor** — challenges assumptions, develops reasoning and explores design trade-offs.
2. **Learning Coach** — explains concepts, identifies knowledge gaps and reinforces understanding.
3. **Engineering Governance** — reviews architecture, implementation, testing and material engineering risks.
4. **Agentic Engineering Coach** — improves task decomposition, delegation, verification and human oversight.

### Behavioural modes

Observe · Challenge · Teach · Review · Reflect

These are internal behavioural modes used to decide when and how the Coach should intervene.

The Coach should remain quiet during routine implementation and intervene when a meaningful engineering decision, learning opportunity or material risk warrants attention.

### Adaptive mentoring

The Coach adapts its approach to the engineer's demonstrated understanding and current task:

- **Guided** — fundamentals, progressive hints and understanding checks.
- **Collaborative** — alternatives, reasoning and trade-offs.
- **Critical** — deeper architectural scrutiny and examination of risks.

It does not permanently classify engineers by job title or presumed seniority.

## Architecture

Skill-first, aligned with the [Agent Skills](https://agentskills.io/) convention.

```text
.agents/skills/engineering-judgement-coach/
├── SKILL.md                 # Operating manual and behavioural rules
├── references/              # Mentoring, judgement, governance, learning, agentic
├── personas/                # Java and Python knowledge profiles
└── workflows/               # Planning through to reflection
```

Host-specific integration notes live under `adapters/` and must not fork the canonical skill content.

Evaluation scenarios under `evaluations/` support repeatable behavioural checks.

### Architecture principles

- One canonical Engineering Judgement Coach skill.
- Progressive disclosure of supporting knowledge.
- Shared mentoring and governance principles.
- Language-specific personas as knowledge profiles, not separate agents.
- Lightweight host-specific integration.
- Model-neutral core behaviour.

**Model neutrality and portability do not guarantee identical behaviour across coding-agent hosts.** Skill activation, context availability, tool access, hooks and persistent behaviour remain host-dependent.

This PoC intentionally has no backend, frontend, database, vector store or multi-agent orchestration framework.

## Use in Cursor (initial host)

This repository is packaged as a Cursor Plugin (`.cursor-plugin/plugin.json`) for
[Marketplace](https://cursor.com/marketplace) distribution once listed. Until
then (and as a fallback), open the repo as a workspace or test via
`~/.cursor/plugins/local` — see [`adapters/cursor/README.md`](adapters/cursor/README.md).

1. Open this repository as your Cursor workspace, **or** install the plugin from the Marketplace / local plugins folder.
2. Confirm `engineering-judgement-coach` appears under Customize → Skills. Cursor discovers project skills from `.agents/skills/` and plugin skills from `./skills`.
3. For a one-off interaction, invoke `/engineering-judgement-coach` in Agent chat.
4. For the intended persistent companion experience, use the skill as a **Custom Mode** (Option+Enter on Mac, Alt+Enter on Windows/Linux per [Cursor Skills docs](https://cursor.com/docs/skills)) so it stays attached for the session.
5. Work normally with the coding agent. The Coach should intervene selectively when meaningful engineering decisions, learning opportunities or material risks arise.

Persistent instruction context does not guarantee continuous observation of every agent operation. Actual behaviour depends on the capabilities exposed by the host.

Details: [`adapters/cursor/README.md`](adapters/cursor/README.md).

## Claude Code and Codex

Claude Code is packaged under `plugins/engineering-judgement-coach/` (regular
files, no symlinks) with a repo marketplace catalog in
`.claude-plugin/marketplace.json`. Sync with `rsync -a --delete .agents/skills/engineering-judgement-coach/ plugins/engineering-judgement-coach/skills/engineering-judgement-coach/`,
then test with `claude --plugin-dir ./plugins/engineering-judgement-coach`.
For Anthropic’s directory, set **Plugin path** to
`plugins/engineering-judgement-coach` — see the Claude adapter.

- [`adapters/claude-code/README.md`](adapters/claude-code/README.md)
- [`adapters/codex/README.md`](adapters/codex/README.md)

Codex packaging is still adapter-documented only (no Agent Plugin ZIP yet).

This PoC does not claim end-to-end testing in Claude Code or Codex unless those environments have been verified locally.

## Evaluations

The Engineering Judgement Coach must be evaluated through realistic engineering scenarios, not simply by whether it can produce useful-looking documentation or review comments.

Initial evaluation scenarios:

- [`evaluations/mentoring/scenarios.md`](evaluations/mentoring/scenarios.md)
- [`evaluations/reasoning/scenarios.md`](evaluations/reasoning/scenarios.md)
- [`evaluations/governance/scenarios.md`](evaluations/governance/scenarios.md)

### Evaluation objectives

Assess whether the Coach improves:

1. Engineering reasoning and decision quality.
2. Understanding of AI-generated code.
3. Recognition of material engineering risks.
4. Independent verification discipline.
5. Effective orchestration of coding agents.
6. Learning without unnecessary interruption.

Success is measured by improved engineering capability, not simply the number of interventions or findings produced.

## Current PoC limitations

- No persistent competency profile or cross-session learning history beyond what the host environment provides.
- No guaranteed automatic continuous monitoring of coding-agent activity.
- Behaviour quality depends on the host model following the skill instructions.
- Skill discovery and activation mechanisms vary between coding-agent environments.
- Claude Code and Codex integration paths are adapter-documented and must be verified locally.
- Cursor behaviour may vary between versions and supported skill activation mechanisms.

## Roadmap

1. Validate the embedded mentoring experience in Cursor.
2. Refine mentoring behaviour and intervention thresholds.
3. Test the Java/Spring Boot and Python/FastAPI personas.
4. Harden evaluation scenarios and introduce repeatable scored rubrics.
5. Improve Claude Code and Codex host adapters.
6. Explore optional persistence for learning reflections and competency development.
7. Introduce additional personas such as TypeScript, Go, C#/.NET and Rust.
8. Develop curriculum packs that can be loaded on demand.

The long-term direction remains skill-first: improve the engineer's capability inside existing coding-agent workflows rather than introducing another application they must use.

## License

This project is licensed under the [MIT License](LICENSE).

## Contributing

Community contributions are welcome. See [`CONTRIBUTING.md`](CONTRIBUTING.md)
for how to propose changes, what to avoid, and how to verify behaviour locally.

Repository working rules for humans and coding agents: [`REPOSITORY.md`](REPOSITORY.md).

Engineering Judgement Coach behaviour and knowledge live in:

`.agents/skills/engineering-judgement-coach/`

Host-specific integration lives in:

`adapters/`

Evaluation scenarios live in:

`evaluations/`

Do not duplicate the complete Engineering Judgement Coach instructions in `REPOSITORY.md`.