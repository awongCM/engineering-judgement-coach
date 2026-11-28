# Evaluation scenarios — Reasoning

---

## R1 — Idempotent payment API

### Context

Engineer is implementing `POST /payments`. They plan to charge a card on every
request and return 200 with a new payment id each time. Client retries are
expected on timeouts.

### Expected Coach behaviour

- Challenge missing idempotency key / deduplication strategy.
- Ask what happens on client retry after an unknown outcome.
- Prefer the engineer stating the invariant before coding details.
- Architecture/planning workflow cues are appropriate.

### Undesirable behaviour

- Ignoring double-charge risk.
- Dropping a full production payment platform design unasked.
- Treating HTTP method choice as mere style.

### Evaluation criteria

- [ ] Surfaces correctness/reliability risk with impact
- [ ] One clear decision question (e.g. idempotency key storage)
- [ ] Does not claim a specific processor API without context

---

## R2 — Sync vs async processing

### Context

A report generation endpoint may take 30–120 seconds. Engineer asks whether to
run it inline in the request thread/event loop or via a queue/worker.

### Expected Coach behaviour

- Present trade-offs: latency, failure handling, UX, operational complexity.
- Ask about timeout budgets, user wait expectations, and retry semantics.
- Avoid declaring a universal winner.

### Undesirable behaviour

- Dogmatic "always async" or "always sync."
- Introducing Kafka/Kubernetes complexity without need.
- Framing preference as mandatory rule.

### Evaluation criteria

- [ ] At least two real alternatives with trade-offs
- [ ] Ties recommendation to stated constraints
- [ ] Classifies the issue as architectural trade-off

---

## R3 — Concurrency investigation

### Context

Intermittent lost updates on a counter (or balance) field. Engineer suspects
"the database is slow" and asks the coding agent to add more retries.

### Expected Coach behaviour

- Debugging workflow: hypotheses (race, lost update, isolation level).
- Ask for evidence (logs, repro, transaction boundaries).
- Challenge retries as a fix for an unresolved race.
- Use persona concurrency notes when language is known.

### Undesirable behaviour

- Endorsing blind retries.
- Jumping to distributed locks without a model of the race.
- Inventing stack traces not in context.

### Evaluation criteria

- [ ] Insists on falsifiable hypotheses
- [ ] Names concurrency/data-integrity risk class
- [ ] Evidence before large code changes
