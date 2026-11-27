# AGENTS.md — AI Engineering Twin

## 1. Project Overview

HHB AI Engineering Twin is a model-neutral AI-powered engineering learning and mentoring application.

Its purpose is to help software engineers:
- Maintain hands-on programming competence.
- Strengthen programming and engineering fundamentals.
- Develop engineering judgement and problem-solving skills.
- Learn multiple programming languages and runtime environments.
- Critically evaluate AI-generated code.
- Become effective at orchestrating agentic coding tools.
- Receive continuous technical mentoring.

**Core philosophy:** The AI should make engineers better thinkers and practitioners, not simply faster producers of code.

## 2. Product Capabilities

The application has three connected capabilities.

### Engineering Tutor
- Explain programming and engineering concepts.
- Generate practical exercises.
- Provide progressive hints.
- Review submitted code.
- Assess conceptual understanding.
- Adapt learning difficulty based on demonstrated competency.

### AI Engineering Mentoring Partner
- Maintain ongoing mentoring conversations.
- Challenge technical assumptions.
- Encourage reflection on engineering decisions.
- Identify knowledge gaps.
- Recommend development goals.
- Track learning progress and reflections.

### Engineering Governance Twin
- Evaluate code quality and maintainability.
- Identify architectural and design weaknesses.
- Explain engineering trade-offs.
- Highlight testing, security, reliability and operational concerns.
- Convert relevant code review findings into learning opportunities.

Keep personal mentoring assessments separate from governance and organisational performance assessments.

## 3. Multi-Language Programming Persona Architecture

The application must support multiple programming languages, runtimes and technology stacks.

Use a shared Programming Persona Registry.

Initial personas:

1. Java / JVM / Spring Boot
2. Python / CPython / FastAPI

Future personas may include:

- JavaScript / Node.js
- TypeScript / Node.js
- Go
- C# / .NET
- Rust

Each persona must describe:

- Language fundamentals.
- Runtime execution model.
- Memory management.
- Concurrency model.
- Ecosystem and frameworks.
- Package management.
- Testing practices.
- Debugging approaches.
- Language-specific idioms.
- Practical exercises.
- Assessment criteria.

### Persona Architecture Rules

- Use one shared learning engine.
- Do not create an independent autonomous agent for each language.
- Resolve the active persona at the workflow level.
- Keep persona knowledge and configuration separate from business logic.
- Support versioned persona definitions.
- Engineers must be able to switch personas without losing shared learning history.
- Adding a persona must not require modifying the core learning engine.

## 4. Learning Modes

Support these learning modes:

1. Learn — Understand a concept.
2. Practice — Solve hands-on exercises.
3. Reverse Engineer — Understand existing code.
4. Challenge — Solve problems with minimal assistance.
5. Compare — Explore implementation differences across runtimes.
6. Reflect — Review engineering decisions and lessons.
7. Agent Orchestration — Practise delegating work to coding agents and evaluating their output.

Encourage independent reasoning before revealing complete answers.

## 5. Shared Engineering Curriculum

The curriculum must distinguish transferable engineering knowledge from language-specific knowledge.

Shared topics:

- Programming fundamentals.
- Data structures and algorithms.
- Object-oriented and functional programming.
- Software design principles.
- Clean code and maintainability.
- Testing strategies.
- Debugging and troubleshooting.
- Database fundamentals.
- API design.
- System design.
- Distributed systems.
- Security fundamentals.
- Performance and reliability.
- Engineering judgement.
- Agentic engineering practices.

Cross-runtime topics should compare how different programming ecosystems solve the same engineering problem.

## 6. Technology Stack

### Backend
- Python
- FastAPI
- Pydantic
- SQLAlchemy
- PostgreSQL

### Frontend
- React
- TypeScript
- Vite

### Infrastructure
- Docker Compose
- GitHub
- Environment-based configuration

### AI Integration
- Provider-neutral LLM abstraction.
- Configurable model selection.
- Provider-specific implementations isolated behind interfaces.
- Prompts and persona definitions separated from business logic.

Do not introduce LangGraph, vector databases or multi-agent orchestration without a demonstrated requirement.

Start with a modular monolith.

## 7. Architecture and Module Boundaries

Use clear separation of responsibilities.

Suggested backend modules:

- `api/` — HTTP endpoints and request handling.
- `agents/` — Shared AI workflow orchestration.
- `learning/` — Learning sessions and curriculum workflows.
- `mentoring/` — Mentoring conversations and reflections.
- `governance/` — Engineering quality assessments.
- `personas/` — Persona schemas, registry and resolver.
- `assessment/` — Competency and exercise evaluation.
- `providers/` — LLM provider integrations.
- `models/` — Domain and persistence models.
- `persistence/` — Database access and migrations.

Keep modules cohesive and avoid unnecessary abstractions.

## 8. Core Domain Entities

Design appropriate domain models for:

- EngineerProfile
- Competency
- LearningObjective
- ProgrammingPersona
- LearningSession
- Exercise
- Assessment
- LearningEvent
- MentoringReflection
- EngineeringDecision
- ReviewFinding

Distinguish:

- Shared engineering competencies.
- Language-specific competencies.
- Runtime-specific competencies.
- Demonstrated practical capabilities.

Do not treat conversation volume or AI interaction frequency as proof of competence.

## 9. Initial Learning Workflow

The first complete vertical slice should work as follows:

1. Engineer opens the application.
2. Selects a programming persona.
3. Selects an engineering topic.
4. Starts a learning session.
5. Receives an explanation.
6. Attempts a practical exercise.
7. Receives progressive hints or code feedback.
8. Completes a knowledge assessment.
9. Receives a learning summary.
10. Updates the engineer competency profile.

Persist learning sessions and assessment results.

## 10. API Design

Introduce endpoints incrementally.

Potential endpoints:

- `GET /health`
- `GET /personas`
- `GET /personas/{persona_id}`
- `POST /learning/sessions`
- `GET /learning/sessions/{session_id}`
- `POST /learning/sessions/{session_id}/interact`
- `POST /learning/exercises/{exercise_id}/submit`
- `GET /learning/profile`
- `GET /learning/curriculum`
- `GET /mentoring/history`

Do not implement every endpoint in the first milestone.

## 11. Engineering Standards

- Use Python type hints.
- Use Pydantic for request and response validation.
- Use clear naming conventions.
- Keep functions and classes focused.
- Follow SOLID principles where appropriate.
- Avoid unnecessary dependencies.
- Write automated unit and integration tests.
- Validate external input.
- Handle errors explicitly.
- Use structured logging where practical.
- Keep secrets outside source control.
- Document non-obvious architectural decisions.
- Keep application configuration environment-driven.

Do not over-engineer the PoC.

## 12. Testing and Evaluation

Test the application at multiple levels:

- Unit tests for domain logic.
- Unit tests for persona registration and resolution.
- API integration tests.
- Provider abstraction tests.
- Learning workflow tests.
- Persona switching tests.

Evaluate learning quality using evidence such as:

- Conceptual understanding.
- Ability to explain a solution.
- Ability to identify mistakes in AI-generated code.
- Independent problem-solving.
- Retention of previously learned concepts.

Do not rely solely on self-reported confidence or user activity.

## 13. Privacy and Security

- Use synthetic code and exercises initially.
- Never commit confidential employer code or documentation.
- Never commit API keys or credentials.
- Separate private mentoring reflections from any future team-level reporting.
- Minimise retained personal information.
- Document data retention and deletion behaviour before expanding beyond a personal PoC.

## 14. Development Workflow

Before implementing a task:

1. Read this AGENTS.md file.
2. Read relevant documentation under `docs/`.
3. Inspect the existing implementation.
4. Understand existing module boundaries.
5. Propose a small implementation plan.
6. Identify architectural implications.

After implementation:

1. Run relevant automated tests.
2. Report files created or modified.
3. Explain important implementation decisions.
4. Document known limitations.
5. Provide commands to run and verify the changes.

Do not rewrite working modules unnecessarily.

Do not silently introduce new frameworks or architectural patterns.

Update documentation when architectural decisions change.

## 15. Implementation Milestones

### Milestone 1 — Foundation
- Repository structure.
- FastAPI scaffold.
- PostgreSQL configuration.
- Health endpoint.
- Provider-neutral LLM interface.
- Persona schema.
- Persona registry and resolver.
- Java and Python persona definitions.
- Unit tests.
- Local setup documentation.

### Milestone 2 — Engineering Tutor
- Learning session creation.
- Topic selection.
- Concept explanation.
- Exercise generation.
- Progressive hints.
- Exercise submission.
- Feedback and assessment.

### Milestone 3 — Competency Profile
- Shared engineering competency model.
- Language-specific proficiency.
- Learning history.
- Evidence-based progress tracking.

### Milestone 4 — Mentoring Partner
- Persistent mentoring conversations.
- Reflection records.
- Development goals.
- Follow-up learning recommendations.

### Milestone 5 — Cross-Runtime Learning
- Java and Python comparison exercises.
- Runtime-specific challenges.
- Shared engineering concept assessments.

### Milestone 6 — Governance Twin
- Code review findings.
- Design and quality assessment.
- Review-to-learning workflows.

## 16. First Implementation Task

Implement Milestone 1 only.

The application must:
- Start locally.
- Expose a working health endpoint.
- Register Java and Python personas.
- Resolve the selected persona.
- Validate persona configurations.
- Pass automated tests.

Do not implement the entire application in one generation.

Do not build the frontend or mentoring workflows yet.

Present the architecture and implementation plan before writing code.

## 17. Definition of Done

A feature is complete when:

- Its intended behaviour is implemented.
- Relevant automated tests pass.
- Existing functionality remains intact.
- Documentation is updated where necessary.
- Local execution instructions are available.
- Known limitations are documented.

Always prioritise maintainability, simplicity, model neutrality and human engineering agency.