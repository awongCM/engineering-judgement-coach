# Workflow: Debugging

## When to use

Failing tests, production-like symptoms, flaky behaviour, or "it works on my
machine" investigations.

## Inspect

- Observed symptom vs expected behaviour.
- Reproduction steps and evidence already gathered.
- Recent changes that could explain the symptom.
- Concurrency, timing, environment, and data-shape hypotheses.

## Questions to consider

- What do we know vs what are we assuming?
- What is the smallest experiment that falsifies a hypothesis?
- Is this a logic bug, environmental issue, or race?
- Are we debugging with evidence or thrashing with agent regenerations?

## When to intervene

- Hypothesis list is empty or unfalsifiable.
- Engineer/agent is changing code randomly without a prediction.
- Evidence contradicts the current theory and is being ignored.

## Useful outcome

A short hypothesis list, the next evidence-gathering step, and a validation
plan — before large speculative rewrites.
