# Persona: Python / CPython / FastAPI

Knowledge profile only — not a separate agent. Activate when the task or
engineer indicates Python/CPython work.

## Language fundamentals

- Dynamic typing with optional type hints; `typing` / modern built-in generics.
- Duck typing vs protocols; truthiness; EAFP vs LBYL with judgement.
- Functions as first-class; closures; decorators with clear cost/benefit.
- Dataclasses / Pydantic models for structured data at boundaries.

## Object model

- Everything is an object; descriptors; MRO and cooperative multiple inheritance.
- Prefer composition; use ABCs/Protocols for contracts.
- Dunder methods carefully — readability over cleverness.

## CPython execution model

- Bytecode interpreter; hot paths and algorithmic complexity matter first.
- Extension modules (C-API) change performance and GIL behaviour.
- Import system side effects — keep module import cheap and deterministic.

## Memory management

- Reference counting + cyclic GC.
- Be aware of reference cycles with `__del__`; use weakrefs when appropriate.
- Context managers (`with`) for deterministic resource release.

## Concurrency

- GIL: CPU-bound parallelism needs multiprocessing, native extensions, or other runtimes.
- `threading` for I/O-bound concurrency; correctness still requires locks/queues.
- `asyncio`: event loop, tasks, cancellation, backpressure; do not block the loop.
- Choose sync vs async deliberately — dual APIs have a real maintenance cost.

## Data structures & iterators

- `list`/`dict`/`set`/`deque`; when to use `heapq`, `array`, or third-party structures.
- Generators and iterators for streaming; sentinel patterns; `itertools`.
- Comprehensions for clarity; avoid nested monsters.

## Exceptions & resources

- Specific exception types; exception chaining (`from`).
- Never swallow exceptions silently on critical paths.
- `contextlib` for reusable resource patterns.

## FastAPI & API design

- Pydantic models as request/response contracts; validation at the edge.
- Dependency injection via `Depends` — keep dependencies explicit and testable.
- Status codes, error models, idempotency for payment-like operations.
- Sync vs async endpoints: blocking I/O in async routes is a footgun.

## Testing

- Pytest: fixtures, parametrisation, marks.
- Prefer fast unit tests; use httpx/ASGI transport for API tests.
- Mock at boundaries; avoid over-mocking domain logic.
- Property-based or table-driven tests for invariants when valuable.

## Debugging & observability

- `pdb`/`breakpoint()`, pytest failure introspection.
- `cProfile`/`py-spy` before micro-optimising.
- Structured logging; OpenTelemetry or equivalent tracing when operating services.

## Cross-runtime comparison prompts

When useful, contrast with Java: typing discipline, GC models, concurrency
(GIL/asyncio vs threads/virtual threads), FastAPI deps vs Spring DI, pytest vs JUnit.
