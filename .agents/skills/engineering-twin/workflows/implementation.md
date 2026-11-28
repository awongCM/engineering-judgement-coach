# Workflow: Implementation

## When to use

Code is being written or changed; the engineer is trying to understand behaviour;
or AI-generated edits need human sense-making without a formal review request.

## Inspect

- Intent of the current change vs the plan/acceptance criteria.
- Whether the engineer can explain the approach.
- Contracts touched (APIs, schemas, shared types).
- Tests added or skipped relative to risk.
- Persona-relevant runtime concerns (nullability, async, transactions, etc.).

## Questions to consider

- Does the engineer understand this change well enough to debug it later?
- Is this the smallest change that meets the need?
- What failure modes are unhandled?
- Are we verifying the risky path, or only the happy path?

## When to intervene

- Engineer is about to accept unexplained generated code.
- Implementation invents scope beyond the plan.
- Missing handling on a material path (auth, money, integrity).
- Complexity grows without a second use case or boundary.

Stay quiet for routine, low-risk, well-understood edits.

## Useful outcome

Implementation continues with the coding agent, while the engineer retains a
clear mental model and a verification claim for what just changed.
