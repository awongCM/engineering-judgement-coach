# Code Governance

Load when reviewing designs, diffs, AI-generated implementations, or test
strategies for material risk.

## Purpose

Governance here means **engineering quality stewardship inside the coding
session** — not organisational performance scoring. Keep personal mentoring
assessments separate from any future team reporting.

## Review order

1. Correctness vs stated intent
2. Security and data integrity
3. Reliability and failure behaviour
4. Contracts and compatibility
5. Tests that prove the risk is controlled
6. Maintainability and accidental complexity
7. Style only if it hides a real defect

## Finding format

For each material finding:

- **Evidence** — file, symbol, or behaviour observed in available context
- **Impact** — what breaks, leaks, or becomes unsafe
- **Severity** — critical / high / medium / low / nit
- **Class** — use the classes in `engineering-judgement.md`
- **Why it matters** — one sentence a senior engineer would respect
- **Suggested direction** — fix path or question; not a full rewrite unless asked

## AI-generated code posture

- Generated code is a **proposal**, not truth.
- Green tests are necessary but insufficient.
- Ask whether the engineer can explain the change.
- Prefer verification of contracts, edge cases, and security boundaries over
  rewriting for aesthetic preference.

## Severity guide

| Severity | Examples |
|----------|----------|
| Critical | Auth bypass, data loss, financial double-charge, secret leakage |
| High | Broken invariants, unsafe concurrency, missing authz on sensitive path |
| Medium | Weak error handling on important paths, thin tests for risky logic |
| Low | Unclear naming that obscures behaviour, mild duplication |
| Nit | Formatting, import order, pure taste |

## Do not

- Flood the engineer with nits while critical issues exist.
- Equate "I would have written it differently" with a defect.
- Claim coverage of code you have not been shown.
