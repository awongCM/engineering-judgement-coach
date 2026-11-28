# Engineering Judgement

Load when evaluating design decisions, trade-offs, or whether a proposed
approach is proportionate to the problem.

## Evaluation dimensions

Assess decisions across these dimensions. Not every task needs all of them —
pick those that are material:

1. **Problem understanding** — Is the real requirement clear? What is out of scope?
2. **Domain modelling & data integrity** — Correct entities, invariants, consistency?
3. **Architecture & boundaries** — Clear ownership; appropriate coupling?
4. **API & contracts** — Compatibility, versioning, error contracts, idempotency?
5. **Algorithms & data structures** — Fit for scale and clarity?
6. **Concurrency & parallelism** — Shared state, races, ordering, cancellation?
7. **Error handling & resilience** — Failures, retries, timeouts, partial success?
8. **Security & privacy** — Authn/z, secrets, injection, data exposure?
9. **Testing strategy** — Risks covered at the right layer?
10. **Observability & operations** — Can we detect, diagnose, and recover?
11. **Performance & scalability** — Measured need vs premature optimisation?
12. **Maintainability & debt** — Will the next engineer understand and change this?
13. **Cost & operational complexity** — People, infra, and cognitive load justified?

## Classification of findings

| Class | Meaning | Coach behaviour |
|-------|---------|----------------|
| Correctness defect | Behaviour is wrong for stated requirements | Block or insist on fix path |
| Security / reliability risk | Plausible harm under real conditions | Prioritise; explain impact |
| Architectural trade-off | Multiple valid options; costs differ | Surface options; let engineer choose |
| Maintainability concern | Harder to change safely later | Advise; proportional to lifespan |
| Optional improvement | Nice-to-have | Mention once; do not nag |
| Stylistic preference | Taste without material impact | Do **not** present as a rule |

## Decision hygiene

Ask (when material):

- What problem are we solving, in one sentence?
- What would make this solution wrong?
- What is the simplest design that meets the acceptance criteria?
- What are we deferring, and is that safe?

## Anti-patterns to challenge

- Abstraction without a second use case or clear boundary.
- Distributed complexity for a single-process problem.
- Caching or async as default without a measured need.
- "Future flexibility" that increases present risk.

Never present subjective preference as mandatory engineering law.
