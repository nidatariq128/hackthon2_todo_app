---
description: "Task list for Phase I Todo Console Application implementation"
---

# Tasks: Phase I Todo Console Application

**Input**: Design documents from `/specs/001-todo-console-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Constitution Compliance**: All tasks MUST adhere to the project constitution:
- Spec-Driven Development: Tasks derived from approved specs and plans only
- Agent Behavior: No manual coding by humans, no feature invention beyond spec
- Phase Governance: No future-phase features in current implementation
- Technology Constraints: Use approved technology stack (Python, FastAPI, SQLModel, Neon DB)
- Quality Principles: Maintain clean architecture and separation of concerns

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `todo_app/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

<!--
  ============================================================================
  IMPORTANT: The tasks below are SAMPLE TASKS for illustration purposes only.

  The /sp.tasks command MUST replace these with actual tasks based on:
  - User stories from spec.md (with their priorities P1, P2, P3...)
  - Feature requirements from plan.md
  - Entities from data-model.md
  - Endpoints from contracts/

  Tasks MUST be organized by user story so each story can be:
  - Implemented independently
  - Tested independently
  - Delivered as an MVP increment

  DO NOT keep these sample tasks in the generated tasks.md file.
  ============================================================================
-->

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure per implementation plan at `todo_app/`
- [ ] T002 Create initial directory structure: `todo_app/models/`, `todo_app/services/`, `todo_app/cli/`
- [ ] T003 [P] Create basic file templates with proper module structure

---
## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

### Task Data Model Implementation

- [x] T004 Create Task data model at `todo_app/models/task.py` with id, description, completed fields (ref: data-model.md, spec.md FR-008, FR-009)
- [x] T005 Implement in-memory storage structure at `todo_app/models/task.py` using list/dict (ref: data-model.md, plan.md "In-Memory Storage Structure")
- [x] T006 Create TaskService class at `todo_app/services/task_service.py` with basic CRUD operations (ref: plan.md "Structure Decision", spec.md FR-002, FR-003, FR-004, FR-005, FR-006)

**Checkpoint**: Core data models ready - business logic implementation can now begin

---
## Phase 3: User Story 1 - Add Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks to their list

**Independent Test**: Users can add a task with a description and see it assigned a unique ID

### Implementation for User Story 1

- [x] T007 Implement add_task method in TaskService with validation (ref: spec.md FR-002, data-model.md "Validation Rules")
- [x] T008 Implement sequential ID generation strategy in TaskService (ref: research.md "Sequential integer ID generation", data-model.md "ID Generation Strategy")
- [x] T009 Create CLI function for adding tasks at `todo_app/cli/menu.py` (ref: spec.md FR-002, contracts/cli-contracts.md "Add Task")
- [x] T010 Add error handling for invalid input in add task functionality (ref: spec.md FR-010, plan.md "Error handling strategy")

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---
## Phase 4: User Story 2 - View Task List (Priority: P1)

**Goal**: Enable users to see all their tasks with completion status

**Independent Test**: Users can view all tasks with their descriptions and completion status

### Implementation for User Story 2

- [x] T011 Implement get_all_tasks method in TaskService (ref: spec.md FR-003, data-model.md "Task Entity")
- [x] T012 Create CLI function for viewing tasks at `todo_app/cli/menu.py` (ref: spec.md FR-003, contracts/cli-contracts.md "View Tasks")
- [x] T013 Format task display with ID, description, and completion status (ref: spec.md FR-003, spec.md "View Task List user story")
- [x] T014 Handle empty task list case with appropriate message (ref: spec.md FR-010, plan.md "Error handling strategy")

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---
## Phase 5: User Story 3 - Mark Task Complete/Incomplete (Priority: P2)

**Goal**: Enable users to toggle task completion status

**Independent Test**: Users can mark tasks as complete or incomplete and see the status change

### Implementation for User Story 3

- [x] T015 Implement mark_task_complete method in TaskService (ref: spec.md FR-004, data-model.md "State Transitions")
- [x] T016 Implement mark_task_incomplete method in TaskService (ref: spec.md FR-004, data-model.md "State Transitions")
- [x] T017 Create CLI function for marking tasks complete at `todo_app/cli/menu.py` (ref: spec.md FR-004, contracts/cli-contracts.md "Mark Task Complete")
- [x] T018 Create CLI function for marking tasks incomplete at `todo_app/cli/menu.py` (ref: spec.md FR-004, contracts/cli-contracts.md "Mark Task Incomplete")
- [x] T019 Add validation for task ID existence in mark complete/incomplete operations (ref: spec.md FR-007, plan.md "Error handling strategy")

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently

---
## Phase 6: User Story 4 - Update Task (Priority: P3)

**Goal**: Enable users to modify task descriptions

**Independent Test**: Users can update a task's description by providing its ID

### Implementation for User Story 4

- [x] T020 Implement update_task method in TaskService with validation (ref: spec.md FR-005, data-model.md "Validation Rules")
- [x] T021 Create CLI function for updating tasks at `todo_app/cli/menu.py` (ref: spec.md FR-005, contracts/cli-contracts.md "Update Task")
- [x] T022 Add validation for task ID existence in update operation (ref: spec.md FR-007, plan.md "Error handling strategy")
- [x] T023 Add validation for new description in update operation (ref: spec.md FR-007, data-model.md "Validation Rules")

**Checkpoint**: At this point, User Stories 1, 2, 3, AND 4 should all work independently

---
## Phase 7: User Story 5 - Delete Task (Priority: P3)

**Goal**: Enable users to remove tasks from their list

**Independent Test**: Users can delete a task by providing its ID

### Implementation for User Story 5

- [x] T024 Implement delete_task method in TaskService (ref: spec.md FR-006, data-model.md "Task Entity")
- [x] T025 Create CLI function for deleting tasks at `todo_app/cli/menu.py` (ref: spec.md FR-006, contracts/cli-contracts.md "Delete Task")
- [x] T026 Add validation for task ID existence in delete operation (ref: spec.md FR-007, plan.md "Error handling strategy")

**Checkpoint**: At this point, User Stories 1, 2, 3, 4, AND 5 should all work independently

---
## Phase 8: CLI Menu and Application Flow

**Goal**: Create the main menu loop and application startup/exit flow

### Implementation for CLI Menu

- [x] T027 Create main menu display function at `todo_app/cli/menu.py` (ref: plan.md "Menu-driven CLI interface", quickstart.md "Using the Application")
- [x] T028 Implement main application loop with menu navigation at `todo_app/cli/menu.py` (ref: plan.md "Menu-driven CLI interface", quickstart.md "Using the Application")
- [x] T029 Create input validation functions for menu selection and task IDs (ref: plan.md "Error handling strategy", spec.md FR-007)
- [x] T030 Implement application exit functionality (ref: quickstart.md "Stopping the Application")
- [x] T031 Create main.py entry point that initializes and runs the application (ref: plan.md "Project Structure", quickstart.md "Running the Application")

**Checkpoint**: Complete application flow with all features integrated

---
## Phase 9: Input Validation and Error Handling

**Goal**: Implement comprehensive input validation and error handling

### Implementation for Validation and Error Handling

- [x] T032 Add comprehensive input validation for all user inputs (ref: spec.md FR-007, plan.md "Error handling strategy")
- [x] T033 Implement error message display for all error conditions (ref: spec.md FR-010, contracts/cli-contracts.md "Error Handling")
- [x] T034 Add validation for empty task descriptions (ref: data-model.md "Validation Rules", spec.md FR-007)
- [x] T035 Add validation for invalid task IDs (ref: plan.md "Error handling strategy", spec.md FR-007)

**Checkpoint**: Complete error handling and validation implemented

---
## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T036 [P] Add docstrings and type hints to all functions and classes
- [x] T037 [P] Add unit tests for Task model at `tests/unit/test_task.py`
- [x] T038 [P] Add unit tests for TaskService at `tests/unit/test_task_service.py`
- [x] T039 [P] Add integration tests for CLI functionality at `tests/integration/test_cli.py`
- [x] T040 [P] Add README with setup and usage instructions
- [x] T041 Run quickstart.md validation to ensure all functionality works as expected

---
## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in priority order (P1 → P2 → P3)
- **CLI Menu (Phase 8)**: Depends on all individual feature implementations
- **Validation (Phase 9)**: Can run in parallel with CLI Menu phase
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 5 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Core implementation before CLI integration
- Validation before error handling
- Individual functionality before integration with main application

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in priority order
- All tests for different components can run in parallel
- Documentation and testing can run in parallel with implementation

---
## Implementation Strategy

### MVP First (User Stories 1 & 2 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add Task)
4. Complete Phase 4: User Story 2 (View Task List)
5. **STOP and VALIDATE**: Test basic functionality independently
6. Complete Phase 8: CLI Menu and Application Flow
7. Complete Phase 9: Validation and Error Handling
8. Deploy/demo if ready

### Full Implementation

1. Complete MVP (Phases 1-4, 8-9) → Basic working app!
2. Add User Story 3 → Mark Complete/Incomplete functionality
3. Add User Story 4 → Update Task functionality
4. Add User Story 5 → Delete Task functionality
5. Add Testing → Ensure all features work correctly
6. Each story adds value without breaking previous stories

---
## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence