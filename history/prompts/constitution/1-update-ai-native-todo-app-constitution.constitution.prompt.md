---
id: 1
title: Update AI-Native Todo App Constitution
stage: constitution
date: 2026-01-07
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: user
command: /sp.constitution
labels: ["constitution", "governance"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
null
---

## Prompt

/sp.constitution

Project: AI-Native Todo Application (In-Memory to Cloud-Native Evolution)

Overview:
This project incrementally develops an AI-powered Todo application across five phases,
progressing from an in-memory Python console app to a fully cloud-native, Kubernetes-
orchestrated, AI-integrated system. Each phase must be implemented with production-grade
engineering discipline, clear documentation, and verifiable functionality.

────────────────────────────────────────
Core Principles
────────────────────────────────────────

- Correctness First:
  All implementations must be functionally correct, deterministic where applicable,
  and aligned with the stated phase requirements.

- Incremental Architecture:
  Each phase must build logically on the previous phase without breaking prior guarantees.

- Clarity & Maintainability:
  Code must be readable, well-structured, and understandable by developers with
  intermediate-to-advanced software engineering experience.

- Reproducibility:
  Any developer should be able to run, test, and validate each phase using the provided
  instructions and configurations.

- AI-Native Design:
  AI components should be treated as first-class system actors, with clear boundaries,
  prompts, and interfaces.

────────────────────────────────────────
Phase-Specific Standards
────────────────────────────────────────

Phase I – In-Memory Python Console App
- No external databases or persistence layers.
- All data stored in memory using Python data structures.
- Clear separation between business logic and I/O.
- Deterministic behavior with predictable outputs.
- Fully runnable from the command line.

Phase II – Full-Stack Web Application
- Frontend: Next.js with clear component structure.
- Backend: FastAPI with well-defined REST endpoints.
- Data Layer: SQLModel with Neon DB.
- API contracts must be explicit and documented.
- No hardcoded secrets; environment-based configuration required.

Phase III – AI-Powered Todo Chatbot
- AI interactions must use OpenAI ChatKit, Agents SDK, and the Official MCP SDK.
- Prompts must be explicit, versioned, and reproducible.
- AI outputs must be validated before mutating application state.
- Tool use and agent reasoning must be observable and debuggable.

Phase IV – Local Kubernetes Deployment
- All services containerized using Docker.
- Kubernetes manifests or Helm charts must be provided.
- Minikube must be sufficient to run the full system locally.
- kubectl-ai and kagent usage must be justified and documented.
- Zero manual steps outside documented commands.

Phase V – Advanced Cloud Deployment
- Kubernetes deployment on DigitalOcean DOKS.
- Event-driven components using Kafka and Dapr.
- Horizontal scalability and fault tolerance must be demonstrated.
- Cloud resources must be minimal, cost-aware, and documented.
- Clear rollback and redeployment strategies required.

────────────────────────────────────────
Key Standards
────────────────────────────────────────

- Code Quality:
  - Idiomatic usage of each language/framework.
  - Linting and formatting applied consistently.
  - No dead code or unused dependencies.

- Documentation:
  - README per phase describing setup, architecture, and usage.
  - Architecture diagrams where complexity increases.
  - Clear migration notes between phases.

- Testing:
  - Phase I–II: Unit tests for core logic.
  - Phase III: Mocked AI interaction tests.
  - Phase IV–V: Smoke tests and deployment validation steps.

- Security:
  - No secrets committed to source control.
  - Principle of least privilege for services.
  - Input validat/sp.constitution

Project: AI-Native Todo Application (In-Memory to Cloud-Native Evolution)

Overview:
This project incrementally develops an AI-powered Todo application across five phases,
progressing from an in-memory Python console app to a fully cloud-native, Kubernetes-
orchestrated, AI-integrated system. Each phase must be implemented with production-grade
engineering discipline, clear documentation, and verifiable functionality.

────────────────────────────────────────
Core Principles
────────────────────────────────────────

- Correctness First:
  All implementations must be functionally correct, deterministic where applicable,
  and aligned with the stated phase requirements.

- Incremental Architecture:
  Each phase must build logically on the previous phase without breaking prior guarantees.

- Clarity & Maintainability:
  Code must be readable, well-structured, and understandable by developers with
  intermediate-to-advanced software engineering experience.

- Reproducibility:
  Any developer should be able to run, test, and validate each phase using the provided
  instructions and configurations.

- AI-Native Design:
  AI components should be treated as first-class system actors, with clear boundaries,
  prompts, and interfaces.

────────────────────────────────────────
Phase-Specific Standards
────────────────────────────────────────

Phase I – In-Memory Python Console App
- No external databases or persistence layers.
- All data stored in memory using Python data structures.
- Clear separation between business logic and I/O.
- Deterministic behavior with predictable outputs.
- Fully runnable from the command line.

Phase II – Full-Stack Web Application
- Frontend: Next.js with clear component structure.
- Backend: FastAPI with well-defined REST endpoints.
- Data Layer: SQLModel with Neon DB.
- API contracts must be explicit and documented.
- No hardcoded secrets; environment-based configuration required.

Phase III – AI-Powered Todo Chatbot
- AI interactions must use OpenAI ChatKit, Agents SDK, and the Official MCP SDK.
- Prompts must be explicit, versioned, and reproducible.
- AI outputs must be validated before mutating application state.
- Tool use and agent reasoning must be observable and debuggable.

Phase IV – Local Kubernetes Deployment
- All services containerized using Docker.
- Kubernetes manifests or Helm charts must be provided.
- Minikube must be sufficient to run the full system locally.
- kubectl-ai and kagent usage must be justified and documented.
- Zero manual steps outside documented commands.

Phase V – Advanced Cloud Deployment
- Kubernetes deployment on DigitalOcean DOKS.
- Event-driven components using Kafka and Dapr.
- Horizontal scalability and fault tolerance must be demonstrated.
- Cloud resources must be minimal, cost-aware, and documented.
- Clear rollback and redeployment strategies required.

────────────────────────────────────────
Key Standards
────────────────────────────────────────

- Code Quality:
  - Idiomatic usage of each language/framework.
  - Linting and formatting applied consistently.
  - No dead code or unused dependencies.

- Documentation:
  - README per phase describing setup, architecture, and usage.
  - Architecture diagrams where complexity increases.
  - Clear migration notes between phases.

- Testing:
  - Phase I–II: Unit tests for core logic.
  - Phase III: Mocked AI interaction tests.
  - Phase IV–V: Smoke tests and deployment validation steps.

- Security:
  - No secrets committed to source control.
  - Principle of least privilege for services.
  - Input validat/sp.constitution

Project: AI-Native Todo Application (In-Memory to Cloud-Native Evolution)

Overview:
This project incrementally develops an AI-powered Todo application across five phases,
progressing from an in-memory Python console app to a fully cloud-native, Kubernetes-
orchestrated, AI-integrated system. Each phase must be implemented with production-grade
engineering discipline, clear documentation, and verifiable functionality.

────────────────────────────────────────
Core Principles
────────────────────────────────────────

- Correctness First:
  All implementations must be functionally correct, deterministic where applicable,
  and aligned with the stated phase requirements.

- Incremental Architecture:
  Each phase must build logically on the previous phase without breaking prior guarantees.

- Clarity & Maintainability:
  Code must be readable, well-structured, and understandable by developers with
  intermediate-to-advanced software engineering experience.

- Reproducibility:
  Any developer should be able to run, test, and validate each phase using the provided
  instructions and configurations.

- AI-Native Design:
  AI components should be treated as first-class system actors, with clear boundaries,
  prompts, and interfaces.

────────────────────────────────────────
Phase-Specific Standards
────────────────────────────────────────

Phase I – In-Memory Python Console App
- No external databases or persistence layers.
- All data stored in memory using Python data structures.
- Clear separation between business logic and I/O.
- Deterministic behavior with predictable outputs.
- Fully runnable from the command line.

Phase II – Full-Stack Web Application
- Frontend: Next.js with clear component structure.
- Backend: FastAPI with well-defined REST endpoints.
- Data Layer: SQLModel with Neon DB.
- API contracts must be explicit and documented.
- No hardcoded secrets; environment-based configuration required.

Phase III – AI-Powered Todo Chatbot
- AI interactions must use OpenAI ChatKit, Agents SDK, and the Official MCP SDK.
- Prompts must be explicit, versioned, and reproducible.
- AI outputs must be validated before mutating application state.
- Tool use and agent reasoning must be observable and debuggable.

Phase IV – Local Kubernetes Deployment
- All services containerized using Docker.
- Kubernetes manifests or Helm charts must be provided.
- Minikube must be sufficient to run the full system locally.
- kubectl-ai and kagent usage must be justified and documented.
- Zero manual steps outside documented commands.

Phase V – Advanced Cloud Deployment
- Kubernetes deployment on DigitalOcean DOKS.
- Event-driven components using Kafka and Dapr.
- Horizontal scalability and fault tolerance must be demonstrated.
- Cloud resources must be minimal, cost-aware, and documented.
- Clear rollback and redeployment strategies required.

────────────────────────────────────────
Key Standards
────────────────────────────────────────

- Code Quality:
  - Idiomatic usage of each language/framework.
  - Linting and formatting applied consistently.
  - No dead code or unused dependencies.

- Documentation:
  - README per phase describing setup, architecture, and usage.
  - Architecture diagrams where complexity increases.
  - Clear migration notes between phases.

- Testing:
  - Phase I–II: Unit tests for core logic.
  - Phase III: Mocked AI interaction tests.
  - Phase IV–V: Smoke tests and deployment validation steps.

- Security:
  - No secrets committed to source control.
  - Principle of least privilege for services.
  - Input validatuccess:
  - Total score target: 1,000 points
  - Seamless transition from in-memory app to cloud-native AI system
  - Demonstrates mastery of AI-native, distributed system design

────────────────────────────────────────
Enforcement
────────────────────────────────────────

If any requirement is ambiguous:
- Default to stricter interpretation
- Prefer explicitness over convenience
- Favor correctness over speed

Failure to meet any core principle invalidates the phase.
/sp.constitution

Project: AI-Native Todo Application (In-Memory to Cloud-Native Evolution)

Overview:
This project incrementally develops an AI-powered Todo application across five phases,
progressing from an in-memory Python console app to a fully cloud-native, Kubernetes-
orchestrated, AI-integrated system. Each phase must be implemented with production-grade
engineering discipline, clear documentation, and verifiable functionality.

────────────────────────────────────────
Core Principles
────────────────────────────────────────

- Correctness First:
  All implementations must be functionally correct, deterministic where applicable,
  and aligned with the stated phase requirements.

- Incremental Architecture:
  Each phase must build logically on the previous phase without breaking prior guarantees.

- Clarity & Maintainability:
  Code must be readable, well-structured, and understandable by developers with
  intermediate-to-advanced software engineering experience.

- Reproducibility:
  Any developer should be able to run, test, and validate each phase using the provided
  instructions and configurations.

- AI-Native Design:
  AI components should be treated as first-class system actors, with clear boundaries,
  prompts, and interfaces.

────────────────────────────────────────
Phase-Specific Standards
────────────────────────────────────────

Phase I – In-Memory Python Console App
- No external databases or persistence layers.
- All data stored in memory using Python data structures.
- Clear separation between business logic and I/O.
- Deterministic behavior with predictable outputs.
- Fully runnable from the command line.

Phase II – Full-Stack Web Application
- Frontend: Next.js with clear component structure.
- Backend: FastAPI with well-defined REST endpoints.
- Data Layer: SQLModel with Neon DB.
- API contracts must be explicit and documented.
- No hardcoded secrets; environment-based configuration required.

Phase III – AI-Powered Todo Chatbot
- AI interactions must use OpenAI ChatKit, Agents SDK, and the Official MCP SDK.
- Prompts must be explicit, versioned, and reproducible.
- AI outputs must be validated before mutating application state.
- Tool use and agent reasoning must be observable and debuggable.

Phase IV – Local Kubernetes Deployment
- All services containerized using Docker.
- Kubernetes manifests or Helm charts must be provided.
- Minikube must be sufficient to run the full system locally.
- kubectl-ai and kagent usage must be justified and documented.
- Zero manual steps outside documented commands.

Phase V – Advanced Cloud Deployment
- Kubernetes deployment on DigitalOcean DOKS.
- Event-driven components using Kafka and Dapr.
- Horizontal scalability and fault tolerance must be demonstrated.
- Cloud resources must be minimal, cost-aware, and documented.
- Clear rollback and redeployment strategies required.

────────────────────────────────────────
Key Standards
────────────────────────────────────────

- Code Quality:
  - Idiomatic usage of each language/framework.
  - Linting and formatting applied consistently.
  - No dead code or unused dependencies.

- Documentation:
  - README per phase describing setup, architecture, and usage.
  - Architecture diagrams where complexity increases.
  - Clear migration notes between phases.

- Testing:
  - Phase I–II: Unit tests for core logic.
  - Phase III: Mocked AI interaction tests.
  - Phase IV–V: Smoke tests and deployment validation steps.

- Security:
  - No secrets committed to source control.
  - Principle of least privilege for services.
  - Input validation at all external boundaries.

────────────────────────────────────────
Constraints
────────────────────────────────────────

- Each phase must be independently runnable.
- Technologies must match the declared stack per phase.
-
## Response snapshot

Updated the project constitution with core principles, phase-specific standards, key standards, constraints, definition of success, and enforcement rules.

## Outcome

- ✅ Impact: Successfully updated project governance and principles.
- 🧪 Tests: No specific tests for constitution update.
- 📁 Files: Updated constitution file.
- 🔁 Next prompts: Review other project templates for consistency.
- 🧠 Reflection: Successfully parsed user input, updated constitution, and generated sync impact report.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
