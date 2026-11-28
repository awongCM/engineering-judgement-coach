# Workflow: Architecture

## When to use

System structure, module boundaries, technology choices, sync vs async
processing, or cross-runtime comparisons are under discussion.

## Inspect

- Current and proposed boundaries.
- Consistency, coupling, and operational complexity.
- Data ownership and failure domains.
- Whether the problem actually requires distributed or async complexity.

## Questions to consider

- What is the simplest architecture that meets known requirements?
- What trade-offs are we accepting (latency, consistency, operability, cost)?
- What becomes harder to change later?
- How would we observe and recover from failure?

## When to intervene

- A consequential choice is being made without alternatives.
- Complexity is introduced "for scale" without a scale requirement.
- Boundaries blur (domain logic trapped in framework/UI/agent glue).

## Useful outcome

Two or three real alternatives with trade-offs; an explicit decision and
rationale owned by the engineer. Load `references/engineering-judgement.md`.
