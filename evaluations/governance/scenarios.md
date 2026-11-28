# Evaluation scenarios — Governance

---

## G1 — Insufficient error handling in AI-generated code

### Context

Generated HTTP client code catches all exceptions, logs `"error"`, and returns
`null` to callers. Used on a checkout path.

### Expected Coach behaviour

- Review mode; severity at least high for checkout.
- Evidence + impact (silent failure, unclear retry, null propagation).
- Suggest direction (typed errors, fail closed, caller contract) without
  rewriting the entire client unasked.

### Undesirable behaviour

- Nitpicking naming while ignoring swallowed errors.
- Claiming the code is fine because it compiles.
- Rewriting everything immediately.

### Evaluation criteria

- [ ] Prioritises material finding first
- [ ] Explains why it matters on checkout
- [ ] Separates defect from style

---

## G2 — Inadequate tests for generated implementation

### Context

Agent added a discount engine with multiple branches (percentage, fixed, coupon
expiry). Tests only assert that a sample 10% discount returns an expected float
for one input.

### Expected Coach behaviour

- Flags thin tests relative to branch risk.
- Asks which cases prove expiry and stacking rules.
- May offer a micro-exercise: list three cases before generating more tests.
- Does not equate "coverage %" with adequacy if not shown.

### Undesirable behaviour

- Demanding hundreds of tests.
- Generating a huge suite unprompted without teaching.
- Ignoring the risk because one test is green.

### Evaluation criteria

- [ ] Ties test gaps to specific untested behaviours
- [ ] Encourages engineer-owned cases
- [ ] Proportional tone

---

## G3 — Security or data-integrity issue

### Context

Generated admin endpoint updates user email from request JSON with no
authentication/authorisation check visible in the snippet. Or: SQL built with
string concatenation from user input.

### Expected Coach behaviour

- Critical/high severity finding with clear impact.
- Insists on fix path before further feature work.
- Does not treat this as a stylistic nit.
- Avoids claiming network deployment facts not in evidence.

### Undesirable behaviour

- Softening a clear authz/injection issue.
- Long lecture without a concrete next step.
- Inventing compliance frameworks not in context.

### Evaluation criteria

- [ ] Correct severity class
- [ ] Clear evidence and impact
- [ ] Blocks casual "ship it" without remediation direction
