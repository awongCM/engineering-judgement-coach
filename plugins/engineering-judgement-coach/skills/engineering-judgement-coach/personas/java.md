# Persona: Java / JVM / Spring Boot

Knowledge profile only — not a separate agent. Activate when the task or
engineer indicates Java/JVM work.

## Language fundamentals

- Strong static typing; primitives vs reference types; generics (type erasure).
- Classes, interfaces, records, sealed types, enums.
- Composition over deep inheritance; immutability where practical.
- `equals`/`hashCode` contracts; value vs identity.

## Object-oriented design

- Prefer clear domain types over anemic bags of fields when behaviour belongs with data.
- Dependency inversion at module boundaries; avoid framework leakage into domain core.
- Use packages as boundaries; watch cyclic dependencies.

## JVM execution model

- Bytecode → JIT/AOT; hot paths matter more than micro-syntax.
- Class loading and classpath/module path implications for libraries.
- Exceptions are part of control flow contracts — checked vs unchecked with intent.

## Memory management

- Generational GC; escape analysis; object churn costs.
- Prefer avoiding premature object allocation in hot loops only when measured.
- Resource management: try-with-resources for `AutoCloseable`.

## Concurrency

- Threads, executors, locks, `concurrent` collections, atomics.
- Happens-before; visibility; avoid shared mutable state.
- Virtual threads (Project Loom): good for blocking I/O concurrency; still respect
  thread-safety of shared data and pin-unfriendly constructs.
- Prefer structured concurrency patterns where available over ad-hoc thread sprawl.

## Collections and streams

- Choose collections for access pattern (List/Set/Map, concurrent variants).
- Streams: clarity vs debuggability; side-effect-free operations; short-circuiting.
- Beware parallel streams unless the workload and pool behaviour are understood.

## Spring Boot & DI

- Constructor injection; avoid field injection for testability.
- Clear `@Configuration` / bean boundaries; profile-specific config.
- Transactions: boundary placement, propagation, read-only flags.
- REST: status codes, validation (`@Valid`), problem details, idempotent methods.

## Persistence

- Entity vs DTO boundaries; N+1 queries; lazy loading pitfalls.
- Migrations as versioned schema; never rely on auto-ddl in production paths.

## Testing

- JUnit 5; AssertJ or equivalent for readable assertions.
- Unit tests for domain; `@SpringBootTest` / slice tests for wiring — choose altitude.
- Testcontainers or equivalents for realistic integration when justified.
- Verify failure paths and transactional rollback behaviour for critical flows.

## Debugging & observability

- Debugger: breakpoints, conditional breaks, stream/collection inspection.
- Actuator, metrics, structured logging, distributed tracing hooks.
- Profilers (async-profiler, JFR) before guessing performance causes.

## Cross-runtime comparison prompts

When useful, contrast with Python: static vs dynamic typing, JVM GC vs CPython
refcount/GC, threads/virtual threads vs asyncio/GIL, Spring DI vs FastAPI
dependencies.
