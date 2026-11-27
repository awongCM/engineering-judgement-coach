# Persona Architecture

A programming persona describes one language, runtime and ecosystem. Personas are data, not
code: the shared learning engine receives the active persona as context. Adding a persona never
requires changing the engine.

## Location and discovery

Each persona lives in `personas/<id>/persona.yaml`. At startup every such file is loaded,
validated and registered. Any invalid file, duplicate id, or `id` that does not match its folder
name stops the application with an error naming the file.

## Schema (`schema_version: 1`)

Unknown keys are rejected everywhere. Strings must be non-empty.

| Field | Type | Notes |
|-------|------|-------|
| `schema_version` | `1` | File-format version (see below) |
| `id` | slug | `^[a-z][a-z0-9-]*$`, equal to the folder name |
| `version` | semver string | Quote it: `"1.0.0"` |
| `display_name`, `language`, `runtime`, `primary_framework`, `summary` | string | |
| `fundamentals`, `runtime_model`, `memory_management`, `concurrency_model`, `ecosystem`, `package_management`, `testing`, `debugging` | knowledge area | All eight required |
| `idioms` | list of `{name, description}` | At least one |
| `exercises` | list of exercise seeds | At least one; ids unique |
| `assessment_criteria` | list of criteria | At least one; ids unique |

**Knowledge area:** `summary` (string), `key_concepts` (at least one string), `tools` (optional
list of strings).

**Exercise seed:** `id` (slug), `title`, `topic`, `learning_mode`, `difficulty`, `prompt`.

- `topic`: `programming_fundamentals`, `data_structures_and_algorithms`,
  `oop_and_functional_programming`, `software_design_principles`,
  `clean_code_and_maintainability`, `testing_strategies`, `debugging_and_troubleshooting`,
  `database_fundamentals`, `api_design`, `system_design`, `distributed_systems`,
  `security_fundamentals`, `performance_and_reliability`, `engineering_judgement`,
  `agentic_engineering_practices`
- `learning_mode`: `learn`, `practice`, `reverse_engineer`, `challenge`, `compare`, `reflect`,
  `agent_orchestration`
- `difficulty`: `beginner`, `intermediate`, `advanced`

**Assessment criterion:** `id` (slug), `scope`, `description`. `scope` is one of:

- `shared`: transferable engineering competence (for example, reasoning about race conditions)
- `language`: specific to the language (for example, the equals/hashCode contract)
- `runtime`: specific to the runtime (for example, JIT warm-up or the GIL)

## Versioning

`version` follows semantic versioning for the persona's content:

- **Patch** (`1.0.1`): wording fixes and clarifications with no change in meaning.
- **Minor** (`1.1.0`): additive content, such as new exercises, criteria, concepts or tools.
- **Major** (`2.0.0`): removing or renaming exercises or criteria, or changing their meaning.
  Future learning records reference `persona_id@version`, so a major bump signals that old
  records refer to content that no longer exists in that form.

`schema_version` is the file format. It changes only when the schema in
`backend/personas/schema.py` changes incompatibly, at which point the loader decides which
schema versions it accepts.

Git holds the history of each persona file. Only the current version is loaded.

## Adding a persona

1. Copy an existing persona: `cp -r personas/python personas/go`.
2. Set `id: go` (must equal the folder name) and `version: "1.0.0"`.
3. Rewrite every section for the new language and runtime. Use synthetic exercises only.
4. Give each exercise and criterion a unique id (for example, `go-ex-001`, `go-ac-001`) and use
   all three criterion scopes.
5. Validate: `uv run pytest tests/unit/test_shipped_personas.py`.
6. Start the app and check `curl -s localhost:8000/personas/go`.

No Python code changes are required.
