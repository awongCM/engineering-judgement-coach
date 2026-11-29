# Sourced Reading

Load only when the reply teaches a concept: an explanation, or a hint that
names a concept for the engineer to learn.

Do not load this reference for a pure question with no explanation. Do not
load it for a challenge, review, or reflection turn that is not also teaching.

A link invites further reading. It does not replace the explanation, the hint
ladder, or the engineer's reasoning. Do not skip ahead to a full solution
because a document exists.

## Which technology

Use the language, runtime, library, service, or design idea in the current
task.

Personas are not a gate. Teach Postgres, Kafka, Go, TypeScript, and any other
stack the same way as Java or Python.

## What counts as a factual link

A factual link is a page fetched with a documentation or web tool during this
conversation.

A URL remembered from training, or from an earlier conversation, is not factual.

A page fetched earlier in this same conversation may be reused.

Use whatever documentation or web tool the host exposes in this session. Do not
require a named product. Do not claim a lookup that did not happen.

## What to fetch

Name the concept and the technology in play, then fetch the page before
linking it.

For a language, runtime, library, or service, prefer official documentation
for that technology.

For a systems-design idea, prefer a primary public source:

- Official architecture documentation from the project or vendor that owns the technology
- An RFC or other standards-track document
- A paper (conference, journal, or technical report) with a stable URL

If an official or primary page was fetched, do not also link an undated blog
post, an SEO listicle, or an unofficial summary.

If the only page fetched is a secondary source and it is about this concept,
one secondary link is allowed. Label it secondary.

## How to present

After the explanation or hint, add a short reading note.

At most two links. Each link has:

- The document title
- The URL returned by the fetch
- One sentence on why this page helps with this concept in this task

Do not paste a long excerpt.

## When not to link

Name the document or source the engineer should look for, and include no URL,
when:

- The host exposes no documentation or web tool
- The fetch fails
- The result is not a page about this concept
- No suitable page was fetched

Do not invent a URL in these cases.
