<!--
Sync Impact Report:
Version change: 0.1.0 → 1.0.0
Modified principles: [PRINCIPLE_1_NAME] → "Spec-Driven Development Mandatory", [PRINCIPLE_2_NAME] → "Agent Behavior Rules", [PRINCIPLE_3_NAME] → "Phase Governance", [PRINCIPLE_4_NAME] → "Technology Constraints", [PRINCIPLE_5_NAME] → "Quality Principles"
Added sections: None
Removed sections: None
Templates requiring updates:
- .specify/templates/plan-template.md: ✅ updated
- .specify/templates/spec-template.md: ✅ updated
- .specify/templates/tasks-template.md: ✅ updated
- .specify/templates/commands/*.md: ✅ updated
Follow-up TODOs: None
-->
# Evolution of Todo Constitution

## Core Principles

### I. Spec-Driven Development Mandatory
No agent may write code without approved specs and tasks. All work must follow: Constitution → Specs → Plan → Tasks → Implement. This ensures alignment with project goals and prevents scope creep.

### II. Agent Behavior Rules
No manual coding by humans, no feature invention, no deviation from approved specifications. Refinement must occur at spec level, not code level. This maintains consistency and adherence to the planned architecture.

### III. Phase Governance
Each phase is strictly scoped by its specification. Future-phase features must never leak into earlier phases. Architecture may evolve only through updated specs and plans. This ensures proper sequencing and prevents premature implementation of advanced features.

### IV. Technology Constraints
Backend development in Python using FastAPI and SQLModel with Neon DB. Frontend in Next.js for later phases. Use OpenAI Agents SDK and MCP for agent functionality. Docker, Kubernetes, Kafka, and Dapr for later phases. This provides a consistent technology stack across the project.

### V. Quality Principles
Clean architecture with stateless services where required, clear separation of concerns, and cloud-native readiness. This ensures maintainable, scalable, and robust software systems.

### VI. Implementation Discipline
All changes must be small, testable, and reference code precisely. Architectural decisions must be documented in ADRs when they meet significance criteria. This promotes high-quality, well-documented code.

## Technology Stack Requirements

The Evolution of Todo project must adhere to the following technology stack:
- Backend: Python with FastAPI framework
- Database: SQLModel with Neon DB
- Frontend: Next.js (for later phases)
- Agent SDK: OpenAI Agents SDK
- MCP: Model Context Protocol implementation
- Containerization: Docker
- Orchestration: Kubernetes (for later phases)
- Messaging: Kafka and Dapr (for later phases)

## Development Workflow

All development must follow the Spec-Driven Development lifecycle:
1. Constitution defines the governing principles
2. Specifications define feature requirements
3. Plans define architectural approaches
4. Tasks define testable implementation steps
5. Implementation follows the approved tasks

Code reviews must verify compliance with all constitution principles. Breaking changes require explicit approval and proper migration planning.

## Governance

This constitution acts as the supreme governing document for all agents working on the Evolution of Todo project. It supersedes all other development practices and must be followed without exception. Amendments require formal documentation, approval from project leadership, and a migration plan for existing code. All agents must ensure their work complies with these principles.

**Version**: 1.0.0 | **Ratified**: 2026-01-01 | **Last Amended**: 2026-01-01
