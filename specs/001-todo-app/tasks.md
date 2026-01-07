# Tasks: In-Memory Python Console Todo Application

**Input**: Design documents from `/specs/001-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan in src/ and tests/
- [X] T002 Initialize Python project with basic configuration
- [ ] T003 [P] Configure linting and formatting tools (flake8, black, mypy)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [X] T004 Create base Task model in src/models/task.py
- [X] T005 [P] Implement in-memory TaskManager service in src/services/task_manager.py
- [X] T006 [P] Setup console interface structure in src/cli/console_app.py
- [X] T007 Create main application entry point in src/main.py
- [ ] T008 Configure error handling and input validation utilities
- [X] T009 Setup basic testing framework with pytest

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks to their todo list with a title and optional description

**Independent Test**: Can be fully tested by adding a new task with a title and optional description, and verifying it appears in the task list

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

- [X] T010 [P] [US1] Unit test for Task model in tests/unit/models/test_task.py
- [X] T011 [P] [US1] Unit test for TaskManager create_task in tests/unit/services/test_task_manager.py
- [X] T012 [P] [US1] Integration test for adding tasks in tests/integration/test_add_task.py

### Implementation for User Story 1

- [X] T013 [P] [US1] Implement Task entity with id, title, description, is_completed in src/models/task.py
- [X] T014 [US1] Implement create_task method in src/services/task_manager.py
- [X] T015 [US1] Implement add_task_prompt in src/cli/console_app.py
- [X] T016 [US1] Add menu option for adding tasks in src/cli/console_app.py
- [X] T017 [US1] Connect add task flow from console to TaskManager in src/main.py
- [X] T018 [US1] Add validation for required title field

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Allow users to view all their tasks with ID, title, description, and completion status

**Independent Test**: Can be fully tested by adding tasks and then viewing the complete list with all details

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [X] T019 [P] [US2] Unit test for TaskManager get_all_tasks in tests/unit/services/test_task_manager_get_all_tasks.py
- [X] T020 [P] [US2] Integration test for viewing tasks in tests/integration/test_view_tasks.py

### Implementation for User Story 2

- [X] T021 [P] [US2] Implement get_all_tasks method in src/services/task_manager.py
- [X] T022 [US2] Implement display_tasks function in src/cli/console_app.py
- [X] T023 [US2] Add menu option for viewing tasks in src/cli/console_app.py
- [X] T024 [US2] Connect view tasks flow from console to TaskManager in src/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Existing Tasks (Priority: P2)

**Goal**: Allow users to update existing tasks (title and description) using their Task ID

**Independent Test**: Can be fully tested by updating a task's title or description and verifying the changes are reflected

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [X] T025 [P] [US3] Unit test for TaskManager update_task in tests/unit/services/test_task_manager_update_task.py
- [X] T026 [P] [US3] Integration test for updating tasks in tests/integration/test_update_task.py

### Implementation for User Story 3

- [X] T027 [P] [US3] Implement update_task method in src/services/task_manager.py
- [X] T028 [US3] Implement update_task_prompt in src/cli/console_app.py
- [X] T029 [US3] Add menu option for updating tasks in src/cli/console_app.py
- [X] T030 [US3] Connect update tasks flow from console to TaskManager in src/main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Mark Tasks as Complete (Priority: P2)

**Goal**: Allow users to mark tasks as complete using their Task ID

**Independent Test**: Can be fully tested by marking a task as complete and verifying its status changes

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [X] T031 [P] [US4] Unit test for TaskManager mark_task_complete in tests/unit/services/test_task_manager_mark_task_complete.py
- [X] T032 [P] [US4] Integration test for marking tasks complete in tests/integration/test_mark_task_complete.py

### Implementation for User Story 4

- [X] T033 [P] [US4] Implement mark_task_complete method in src/services/task_manager.py
- [X] T034 [US4] Implement mark_task_complete_prompt in src/cli/console_app.py
- [X] T035 [US4] Add menu option for marking tasks complete in src/cli/console_app.py
- [X] T036 [US4] Connect mark complete flow from console to TaskManager in src/main.py

---

## Phase 7: User Story 5 - Delete Tasks (Priority: P3)

**Goal**: Allow users to delete tasks using their Task ID

**Independent Test**: Can be fully tested by deleting a task and verifying it no longer appears in the task list

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [X] T037 [P] [US5] Unit test for TaskManager delete_task in tests/unit/services/test_task_manager_delete_task.py
- [X] T038 [P] [US5] Integration test for deleting tasks in tests/integration/test_delete_task.py

### Implementation for User Story 5

- [X] T039 [P] [US5] Implement delete_task method in src/services/task_manager.py
- [X] T040 [US5] Implement delete_task_prompt in src/cli/console_app.py
- [X] T041 [US5] Add menu option for deleting tasks in src/cli/console_app.py
- [X] T042 [US5] Connect delete tasks flow from console to TaskManager in src/main.py

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T043 [P] Documentation updates in README.md
- [ ] T044 Code cleanup and refactoring
- [ ] T045 Error handling improvements across all user stories
- [ ] T046 [P] Additional unit tests in tests/unit/
- [ ] T047 Input validation enhancements
- [ ] T048 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 5 (P3)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for Task model in tests/unit/models/test_task.py"
Task: "Unit test for TaskManager create_task in tests/unit/services/test_task_manager.py"
Task: "Integration test for adding tasks in tests/integration/test_add_task.py"

# Launch all models for User Story 1 together:
Task: "Implement Task entity with id, title, description, is_completed in src/models/task.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence