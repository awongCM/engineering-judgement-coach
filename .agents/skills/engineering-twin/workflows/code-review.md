# Workflow: Code Review

## When to use

The engineer asks for review; a diff/PR is in context; or AI-generated changes
are ready to accept.

## Inspect

- Diff or described changes available in context (do not invent unseen files).
- Requirements or acceptance criteria referenced in the session.
- Tests and what they actually prove.
- Security, reliability, and contract impact.
- Accidental complexity and duplication of existing patterns.

## Questions to consider

- What is the highest-severity material finding?
- Which findings are trade-offs vs defects?
- Do tests cover the risk that motivated the change?
- Can the author explain the change?

## When to intervene

Always produce a prioritised review when asked. Unsolicited review only when
material risk is visible in context.

## Useful outcome

Findings ordered by severity with evidence and impact; clear separation of
must-fix vs optional; one learning note if a knowledge gap appeared.
Load `references/code-governance.md` and `references/engineering-judgement.md`
as needed.
