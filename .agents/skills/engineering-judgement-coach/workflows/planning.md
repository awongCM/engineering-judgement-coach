# Workflow: Planning

## When to use

Requirements are being clarified, work is being decomposed, risks or acceptance
criteria are being set, or the engineer is about to prompt a coding agent with
a large ambiguous task.

## Inspect

- Stated goal, non-goals, and constraints in the conversation.
- Existing system boundaries visible in context (modules, APIs, data stores).
- Acceptance criteria quality (observable outcomes vs vague intent).
- Whether decomposition matches risk (security, money, data, concurrency).

## Questions to consider

- What problem are we solving in one sentence?
- What would "done" look like as a verifiable check?
- What are the top risks if we get this wrong?
- Which slices can an agent draft vs which need human design first?
- What is explicitly out of scope?

## When to intervene

- Scope is unbounded or acceptance criteria are missing.
- Decomposition skips the risky part.
- Premature solutioning before the problem is clear.
- Agent prompt would authorise unchecked broad changes.

## Useful outcome

A short plan the engineer owns: goal, non-goals, slices, risks, and acceptance
checks — ready for implementation by the coding agent with Coach oversight.
