<!--
SYNC IMPACT REPORT
==================
Version Change: (none) → 1.0.0 (NEW CONSTITUTION)

Modified Principles: N/A (initial creation)

Added Sections:
- Spec-Driven Development (Mandatory)
- Agent Behavior Rules
- Phase Governance
- Technology Stack Requirements
- Quality Principles

Removed Sections: N/A

Template Updates: ✅ Verified - No template changes required
- plan-template.md: Constitution Check section is generic and accepts any principles
- spec-template.md: No constitution-specific references
- tasks-template.md: No constitution-specific references
- commands/: No command files exist

Follow-up TODOs: None
-->

# Evolution of Todo Constitution

**Supreme governing document for all agents across Phase I through Phase V**

## Core Principles

### I. Spec-Driven Development (MANDATORY)

**Non-Negotiable Workflow**: All work MUST follow the strict sequence: Constitution → Specs → Plan → Tasks → Implement

- No agent may write code without approved specs and tasks
- Implementation work without preceding artifacts is prohibited
- Spec creation and amendment must occur at specification level, not code level
- Refinement of requirements happens before any implementation begins
- Every feature MUST have: spec.md (requirements), plan.md (architecture), tasks.md (implementation)

**Rationale**: Prevents scope creep, ensures alignment, and maintains architectural integrity across phases. Without this workflow, agents risk implementing unvetted features, introducing technical debt, or violating phase boundaries.

---

### II. Agent Behavior Rules

**Autonomous Development with Strict Guardrails**:

- No manual coding by humans - all code must be produced by agents
- No feature invention - agents implement ONLY what is specified
- No deviation from approved specifications - implementation must match spec exactly
- When requirements are unclear, agents must invoke clarification via user interaction before proceeding
- Refinement and discovery of missing details must occur at spec level through targeted questions

**Rationale**: Ensures consistency, prevents human error, and maintains a single source of truth. Agents are implementation engines, not architects or product managers. Spec-level refinement prevents code-level churn from changing requirements.

---

### III. Phase Governance

**Strict Phase Boundaries**:

- Each phase (I through V) is strictly scoped by its specification
- Future-phase features MUST NOT leak into earlier phases
- Architecture may evolve ONLY through updated specs and plans
- Phase transitions require explicit specification approval
- Cross-phase dependencies must be documented in plan.md with clear interfaces

**Rationale**: Prevents premature optimization, ensures each phase delivers value, and maintains architectural coherence. Phase leakage causes complexity bloat and undermines incremental delivery.

---

### IV. Technology Stack Requirements

**Backend (All Phases)**:

- Python (version per phase spec)
- FastAPI for web services
- SQLModel for data modeling
- Neon DB for persistent storage

**Agent Framework**:

- OpenAI Agents SDK (for multi-agent orchestration)
- MCP (Model Context Protocol) for external tool integration

**Frontend (Later Phases - Phase III+)**:

- Next.js for web applications

**Infrastructure (Later Phases - Phase IV+)**:

- Docker for containerization
- Kubernetes for orchestration
- Kafka for event streaming
- Dapr for microservice patterns

**Rationale**: Consistency across phases reduces cognitive load and enables incremental complexity. Framework choices balance developer productivity with enterprise-grade capabilities.

---

### V. Quality Principles

**Clean Architecture and Cloud-Native Design**:

- Clean architecture with separation of concerns (domain, application, infrastructure)
- Stateless services where required (scalability requirement)
- Clear separation between business logic and external concerns
- Cloud-native readiness from inception (stateless, containerizable, observable)
- Explicit interfaces and contracts between components
- Dependency inversion and dependency injection patterns

**Rationale**: Enables testability, maintainability, and scalability. Clean architecture ensures the codebase can evolve without massive refactoring. Cloud-native design prevents architectural debt when scaling to distributed systems.

---

## Implementation Guardrails

### Required Artifacts

Every feature MUST produce:

1. **spec.md**: User stories, requirements, success criteria, entities
2. **plan.md**: Architecture decisions, data model, contracts, project structure
3. **tasks.md**: Testable, dependency-ordered implementation tasks

### Forbidden Practices

- Coding without spec approval
- Implementing features not in spec
- Deviating from plan architecture without explicit amendment
- Skipping tasks or reordering without justification
- Hand-written code without agent generation

### Required Reviews

- Constitution compliance check in every plan.md
- Technology stack alignment verification
- Phase boundary validation
- Complexity justification for any principle deviation

## Governance

### Amendment Process

**Constitution Versioning**: MAJOR.MINOR.PATCH
- MAJOR: Backward incompatible governance changes or principle removal
- MINOR: New principles added or material expansion of guidance
- PATCH: Clarifications, wording fixes, non-semantic refinements

**Amendment Workflow**:
1. Amendment proposed via `/sp.constitution` with clear rationale
2. All dependent templates updated (plan-template.md, spec-template.md, tasks-template.md)
3. Sync Impact Report generated and reviewed
4. Version incremented according to semantic versioning
5. Ratification date recorded in constitution header
6. All agents MUST acknowledge and comply with updated constitution

### Compliance Enforcement

- All plans MUST include Constitution Check section
- Any principle deviation MUST be justified in Complexity Tracking
- Architecturally significant decisions MUST be recorded as ADRs
- Review process MUST verify constitution adherence before implementation

### Supremacy

This constitution supersedes all other practices, guidelines, and conventions. In case of conflict between this document and any other documentation, this constitution takes precedence.

**Version**: 1.0.0 | **Ratified**: 2025-12-31 | **Last Amended**: 2025-12-31
