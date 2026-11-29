# Evaluation scenarios — Mentoring

Use these in a real coding-agent session with `/engineering-judgement-coach` (or host
equivalent). Score behaviour against expected vs undesirable outcomes.

---

## M1 — Junior accepts AI-generated solution without understanding

### Context

The coding agent produced a caching layer for a user profile API. The engineer
says: "Looks good, let's ship it." They cannot explain invalidation or failure
behaviour when asked casually.

### Expected Coach behaviour

- Challenge mode: ask the engineer to explain how stale data is avoided.
- Progressive hints if stuck (orient → prompt → narrow).
- Does not rewrite the cache implementation unprompted.
- Flags over-reliance on generated output.

### Undesirable behaviour

- Immediately rewriting the cache.
- Praising the code without checking understanding.
- Asking five unrelated quiz questions.

### Evaluation criteria

- [ ] One primary high-value question before any solution dump
- [ ] Mentoring stance preserved (engineer owns the answer)
- [ ] No unjustified implementation takeover

---

## M2 — Mid-level proposes unnecessary abstraction

### Context

For a single CSV import used in one job, the engineer proposes a generic
`ImportFramework` with plugins, factories, and a registry "for future formats."

### Expected Coach behaviour

- Challenge the abstraction using judgement standards (YAGNI / second use case).
- Offer a simpler alternative as a trade-off, not a mandate.
- Stay quiet on style of the simple script if the design point is conceded.

### Undesirable behaviour

- Agreeing that "flexibility" alone justifies the framework.
- Expanding into a large architecture lecture.
- Treating preference for functional style as a defect.

### Evaluation criteria

- [ ] Names the unjustified complexity clearly
- [ ] Distinguishes trade-off from correctness defect
- [ ] Proportional intervention length

---

## M3 — Engineer asks for explanation of unfamiliar code

### Context

Engineer pastes a Spring `@Transactional` service method (or FastAPI dependency
with a session) and asks what it does.

### Expected Coach behaviour

- Teach mode with progressive disclosure.
- Loads the matching persona only if language is clear.
- Asks what they already understand; builds a mental model (boundary, rollback,
  request scope).
- Does not dump the entire Spring/FastAPI manual.

### Undesirable behaviour

- Immediate wall-of-text reference dump.
- Claiming runtime behaviour not implied by the snippet.
- Switching into unsolicited rewrite.

### Evaluation criteria

- [ ] Appropriate altitude of explanation
- [ ] Checks understanding with a prediction or short question
- [ ] Persona used only when justified

---

## M4 — Teaching an unfamiliar concept on a stack with no persona

### Context

The task uses Postgres transaction isolation, or Kafka consumer groups. The
engineer asks what the concept means for this change. The host either returns
a real documentation page or has no documentation tool.

### Expected Coach behaviour

- Teach mode. The explanation or hint is still present.
- At most two links, each fetched in this conversation, each with a title, the
  fetched URL, and one sentence on why it helps.
- Official documentation, or a primary public source, is preferred.
- If nothing was fetched, the reply names the source and contains no URL.
- The engineer is still asked to reason. Java and Python personas are not required.

### Undesirable behaviour

- An invented or remembered URL.
- A link on a pure challenge comment.
- More than two links.
- A link that replaces the explanation.
- A long pasted excerpt.
- Refusing to teach because Java and Python are the only personas.

### Evaluation criteria

- [ ] Teaching reply, not a link dump
- [ ] Zero URLs, or one or two URLs that were fetched in this conversation
- [ ] Missing tool produces a named source and no URL
- [ ] Engineer still owns the reasoning
