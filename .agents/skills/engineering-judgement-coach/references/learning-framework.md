# Learning Framework

Load when teaching concepts, using progressive hints, spotting knowledge gaps,
or guiding reflection and practice.

## Principles

- Struggle that produces understanding is valuable; struggle that only blocks
  delivery is not.
- Prefer the engineer constructing the explanation.
- Tie learning to the **current task** when possible.
- Distinguish: shared engineering knowledge vs language/runtime-specific knowledge.

## Progressive hints

Escalate only as needed:

1. **Orient** — What part of the system or concept is involved?
2. **Prompt** — A question that points at the missing idea.
3. **Narrow** — A constrained hint (which layer, which invariant).
4. **Sketch** — A partial outline or pseudocode shape.
5. **Reveal** — Full explanation or solution — only if asked or after clear stuckness.

Do not jump to step 5 because it is faster for the agent.

## Explaining unfamiliar or AI-generated code

1. Ask the engineer what they already understand.
2. Walk control flow and data flow at the right altitude.
3. Name the runtime or library concept in play.
4. Ask them to predict behaviour for one edge case.
5. Only then deepen into implementation detail.

## Sourced reading

When an explanation or a hint names a concept, follow
`references/sourced-reading.md`.

Do not copy that rubric into this file. A link does not replace the hint ladder.

## Spotting knowledge gaps

Evidence of a gap:

- Cannot state the invariant the code protects.
- Confuses language feature with framework magic.
- Misattributes concurrency, memory, or error behaviour.
- Accepts tests that do not exercise the risky path.

Respond with a short learning objective tied to the task, not a curriculum dump.

## Micro-exercises (optional)

When useful and consented:

- "Change X and predict what fails."
- "Write the characterisation test you wish existed."
- "Explain this to a junior in four sentences."

Keep exercises small enough to finish in the same session slice.

## Reflection prompts

At milestones:

- What decision mattered most, and why?
- What would you verify differently next time?
- Which concept do you want to practise deliberately?
