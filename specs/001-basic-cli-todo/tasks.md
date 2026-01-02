---
description: "Task list for Phase I Basic CLI Todo (Intermediate Level) implementation"
---

# Tasks: Basic CLI Todo (Phase I - Intermediate Level)

**Feature Branch**: `001-basic-cli-todo`
**Input**: Design documents from `/specs/001-basic-cli-todo/`
**Prerequisites**: plan.md, spec.md, data-model.md, quickstart.md
**Tests**: Tests are included to validate each user story independently

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies on incomplete tasks)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths align with plan.md project structure

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project directory structure per plan.md
  - **Description**: Create src/models/, src/services/, src/cli/, src/lib/, tests/unit/, tests/integration/ directories with __init__.py files
  - **Preconditions**: None
  - **Expected Output**: All directories created with __init__.py files
  - **Artifacts Created**: src/__init__.py, src/models/__init__.py, src/services/__init__.py, src/cli/__init__.py, src/lib/__init__.py, tests/__init__.py, tests/unit/__init__.py, tests/integration/__init__.py
  - **References**: plan.md:Project Structure section

- [ ] T002 Initialize pytest configuration
  - **Description**: Create pytest.ini with test discovery patterns for tests/
  - **Preconditions**: T001 complete
  - **Expected Output**: pytest configured and discoverable tests
  - **Artifacts Created**: pytest.ini
  - **References**: plan.md:Technical Context (Testing)

- [ ] T003 Create conftest.py for pytest fixtures
  - **Description**: Create tests/conftest.py with fixtures for TodoService and Task objects
  - **Preconditions**: T001 complete
  - **Expected Output**: Shared fixtures available for all tests
  - **Artifacts Created**: tests/conftest.py
  - **References**: quickstart.md:Testing section

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**CRITICAL**: No user story work can begin until this phase is complete

- [ ] T004 [P] Create Task data model class in src/models/task.py
  - **Description**: Implement Priority enum (HIGH, MEDIUM, LOW), Status enum (COMPLETE, INCOMPLETE), and Task class with all fields: id, title, description, priority, tags, status, created_at. Add validation for title (1-200 chars, not empty/whitespace). Default priority is MEDIUM, default status is INCOMPLETE, default tags is empty list.
  - **Preconditions**: T001 complete
  - **Expected Output**: Task class with enums, validation, raises ValueError for invalid inputs
  - **Artifacts Created**: src/models/task.py
  - **References**: data-model.md:Entity: Task, spec.md:FR-015, FR-016, FR-017, FR-020, FR-021

- [ ] T005 [P] Create validation utilities in src/lib/validators.py
  - **Description**: Implement validate_title(title) -> tuple[bool, str], validate_priority(priority_str) -> tuple[bool, Priority, str], parse_tags(tags_input) -> List[str]. Handle case-insensitive priority matching.
  - **Preconditions**: T004 complete (Priority enum available)
  - **Expected Output**: Validation functions return (success, value/error) tuples
  - **Artifacts Created**: src/lib/validators.py
  - **References**: data-model.md:Validation Utilities, plan.md:lib/validators.py

- [ ] T006 Create TodoService class in src/services/todo_service.py
  - **Description**: Implement TodoService with _tasks list, _next_id counter, _current_sort, _current_filter. Add methods: add_task(), get_all_tasks(), get_task_by_id(), update_task(), delete_task(), mark_complete(), mark_incomplete(), search_tasks(), filter_tasks(), sort_tasks(), get_display_tasks(). Maintain creation order, never reuse IDs.
  - **Preconditions**: T004, T005 complete
  - **Expected Output**: Service with all CRUD + search/filter/sort operations
  - **Artifacts Created**: src/services/todo_service.py
  - **References**: plan.md:Task Storage and Identification, data-model.md:Data Access Patterns, spec.md:FR-001 through FR-051

- [ ] T007 Create CLI input module in src/cli/input.py
  - **Description**: Implement get_menu_choice(min_val, max_val), get_task_id(), get_task_title(), get_task_description(), get_priority_input(), get_tags_input(). All functions validate input and display error messages for invalid input.
  - **Preconditions**: T001 complete
  - **Expected Output**: Input functions with validation and re-prompt on error
  - **Artifacts Created**: src/cli/input.py
  - **References**: plan.md:CLI Control Flow, spec.md:FR-009

- [ ] T008 Create CLI output module in src/cli/output.py
  - **Description**: Implement display_task(task), display_task_list(tasks), display_main_menu(), display_filter_menu(), display_sort_menu(), display_search_prompt(), display_error(message), display_success(message). Format: [ID] [X/ ] Priority Title with tags and description.
  - **Preconditions**: T001 complete
  - **Expected Output**: Consistent output formatting with all task details
  - **Artifacts Created**: src/cli/output.py
  - **References**: plan.md:Output Formatting, spec.md:FR-010

- [ ] T009 Create CLI menu module in src/cli/menu.py
  - **Description**: Implement display_main_menu() with 10 options, display_filter_menu() with 5 options, display_sort_menu() with 4 options. Use clear formatting with headers and separators.
  - **Preconditions**: T001 complete
  - **Expected Output**: Menu displays correctly with all options numbered
  - **Artifacts Created**: src/cli/menu.py
  - **References**: plan.md:Main Menu Structure, spec.md:FR-047, FR-048

- [ ] T010 Create unit tests for Task model in tests/unit/test_task_model.py
  - **Description**: Write tests for Task creation with all fields, validation (empty title, long title, invalid priority), default values, status transitions. Test Priority and Status enums.
  - **Preconditions**: T004 complete
  - **Expected Output**: All tests pass, validates Task model constraints
  - **Artifacts Created**: tests/unit/test_task_model.py
  - **References**: spec.md:FR-007, FR-008, FR-015, FR-016, FR-017

- [ ] T011 [P] Create unit tests for validators in tests/unit/test_validators.py
  - **Description**: Write tests for validate_title (valid, empty, whitespace, too long), validate_priority (valid, invalid, case-insensitive), parse_tags (empty, single, multiple, whitespace).
  - **Preconditions**: T005 complete
  - **Expected Output**: All validator tests pass
  - **Artifacts Created**: tests/unit/test_validators.py
  - **References**: data-model.md:Validation Utilities

- [ ] T012 [P] Create unit tests for TodoService in tests/unit/test_todo_service.py
  - **Description**: Write tests for: add_task (with all fields), get_task_by_id (exists, not found), update_task (all fields), delete_task, mark_complete/incomplete, search_tasks (all fields), filter_tasks (status, priority, tag), sort_tasks (alphabetical, priority, creation), non-reusable IDs.
  - **Preconditions**: T006 complete
  - **Expected Output**: All service tests pass, validates business logic
  - **Artifacts Created**: tests/unit/test_todo_service.py
  - **References**: spec.md:All functional requirements, data-model.md:Data Access Patterns

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Add Task with Priority and Tags (Priority: P1) MVP

**Goal**: Allow users to create new tasks with title, optional description, priority, and optional tags

**Independent Test**: Run application, select option 1, enter task details, verify task added with correct values via option 2

### Implementation for User Story 1

- [ ] T013 [US1] Implement main application loop in src/cli/main.py
  - **Description**: Implement main() function with infinite loop that: displays main menu, reads user input (1-10), routes to handler functions, handles exit (option 10) with "Goodbye!" message, handles KeyboardInterrupt gracefully.
  - **Preconditions**: T006, T007, T008, T009 complete
  - **Expected Output**: Application runs, displays menu loop, accepts input, exits cleanly
  - **Artifacts Created**: src/cli/main.py
  - **References**: plan.md:Looping and Exit Strategy, spec.md:FR-047, FR-048, FR-049, FR-050

- [ ] T014 [US1] Implement add_task CLI handler in src/cli/main.py
  - **Description**: Implement handle_add_task() that: prompts for title (required), description (optional), priority (optional, default Medium), tags (optional, comma-separated). Validates all inputs, calls TodoService.add_task(), displays confirmation with task ID or error messages.
  - **Preconditions**: T006, T007 complete (TodoService and input functions)
  - **Expected Output**: User can add tasks with all optional fields
  - **Artifacts Modified**: src/cli/main.py
  - **References**: spec.md:User Story 1, plan.md:Add Task Flow, spec.md:FR-001, FR-002, FR-007, FR-008, FR-015, FR-016, FR-017, FR-020, FR-021, FR-025

- [ ] T015 [US1] Create integration test for Add Task in tests/integration/test_cli_integration.py
  - **Description**: Write tests for: add_task_minimal (title only, defaults), add_task_full (all fields), add_task_empty_title (error), add_task_long_title (error), add_task_invalid_priority (error), add_task_tags (comma-separated).
  - **Preconditions**: T014 complete
  - **Expected Output**: All add task scenarios validated
  - **Artifacts Modified**: tests/integration/test_cli_integration.py
  - **References**: spec.md:User Story 1 Acceptance Scenarios

**Checkpoint**: User Story 1 is functional and independently testable

---

## Phase 4: User Story 2 - View Task List (Priority: P1)

**Goal**: Allow users to view all tasks with ID, status, priority, title, description, and tags

**Independent Test**: Add multiple tasks with different priorities/tags, select option 2, verify all displayed correctly with current sort order

### Implementation for User Story 2

- [ ] T016 [US2] Implement view_tasks CLI handler in src/cli/main.py
  - **Description**: Implement handle_view_tasks() that: calls TodoService.get_display_tasks() to get filtered/sorted tasks, displays "No tasks found" if empty, otherwise displays each task with ID, status indicator ([X]/[ ]), priority, title, description (if present), tags (comma-separated or "No tags").
  - **Preconditions**: T006, T008 complete
  - **Expected Output**: User sees all tasks with all fields in current sort order
  - **Artifacts Modified**: src/cli/main.py
  - **References**: spec.md:User Story 2, plan.md:View Task List Flow, spec.md:FR-003, FR-014, FR-023

- [ ] T017 [US2] Create integration tests for View Task List in tests/integration/test_cli_integration.py
  - **Description**: Write tests for: view_tasks_empty (no tasks message), view_tasks_with_items (all fields displayed), view_tasks_with_tags (comma-separated), view_tasks_sort_order (creation, alphabetical, priority).
  - **Preconditions**: T016 complete
  - **Expected Output**: All view scenarios validated
  - **Artifacts Modified**: tests/integration/test_cli_integration.py
  - **References**: spec.md:User Story 2 Acceptance Scenarios

**Checkpoint**: User Stories 1 and 2 are both independently functional

---

## Phase 5: User Story 3 - Mark Task Complete/Incomplete (Priority: P1)

**Goal**: Allow users to toggle task completion status by ID

**Independent Test**: Add tasks, mark as complete, view list to verify status changed, mark as incomplete

### Implementation for User Story 3

- [ ] T018 [US3] Implement mark_complete CLI handler in src/cli/main.py
  - **Description**: Implement handle_mark_complete() that: prompts for task ID, validates numeric ID, checks task exists and not already complete, calls TodoService.mark_complete(), displays confirmation or error (not found, already complete).
  - **Preconditions**: T006, T007 complete
  - **Expected Output**: User can mark incomplete tasks as complete
  - **Artifacts Modified**: src/cli/main.py
  - **References**: spec.md:User Story 3, plan.md:Mark Complete Flow, spec.md:FR-004, FR-009, FR-051

- [ ] T019 [US3] Implement mark_incomplete CLI handler in src/cli/main.py
  - **Description**: Implement handle_mark_incomplete() that: prompts for task ID, validates numeric ID, checks task exists and not already incomplete, calls TodoService.mark_incomplete(), displays confirmation or error (not found, already incomplete).
  - **Preconditions**: T006, T007 complete
  - **Expected Output**: User can mark complete tasks as incomplete
  - **Artifacts Modified**: src/cli/main.py
  - **References**: spec.md:User Story 3, plan.md:Mark Incomplete Flow, spec.md:FR-004, FR-009, FR-051

- [ ] T020 [US3] Create integration tests for Mark Complete/Incomplete in tests/integration/test_cli_integration.py
  - **Description**: Write tests for: mark_complete_valid, mark_complete_not_found (error), mark_complete_already_complete (error), mark_incomplete_valid, mark_incomplete_not_found (error), mark_incomplete_already_incomplete (error).
  - **Preconditions**: T018, T019 complete
  - **Expected Output**: All status toggle scenarios validated
  - **Artifacts Modified**: tests/integration/test_cli_integration.py
  - **References**: spec.md:User Story 3 Acceptance Scenarios

**Checkpoint**: User Stories 1, 2, and 3 are all independently functional

---

## Phase 6: User Story 4 - Update Task (Priority: P2)

**Goal**: Allow users to modify existing task's title, description, priority, or tags by ID

**Independent Test**: Add task, select option 5, enter ID and new details, verify changes via view

### Implementation for User Story 4

- [ ] T021 [US4] Implement update_task CLI handler in src/cli/main.py
  - **Description**: Implement handle_update_task() that: prompts for task ID, validates ID exists, displays update options (1. Title, 2. Description, 3. Priority, 4. Tags, 5. All), prompts for new value(s), validates inputs, calls TodoService.update_task(), displays confirmation or error.
  - **Preconditions**: T006, T007 complete
  - **Expected Output**: User can update any or all task fields
  - **Artifacts Modified**: src/cli/main.py
  - **References**: spec.md:User Story 4, plan.md:Update Task Flow, spec.md:FR-005, FR-008, FR-009, FR-019, FR-024

- [ ] T022 [US4] Create integration tests for Update Task in tests/integration/test_cli_integration.py
  - **Description**: Write tests for: update_title_valid, update_description_valid, update_priority_valid, update_tags_valid, update_all_fields, update_empty_title (error), update_long_title (error), update_invalid_priority (error), update_not_found (error).
  - **Preconditions**: T021 complete
  - **Expected Output**: All update scenarios validated
  - **Artifacts Modified**: tests/integration/test_cli_integration.py
  - **References**: spec.md:User Story 4 Acceptance Scenarios

**Checkpoint**: User Stories 1-4 are all independently functional

---

## Phase 7: User Story 5 - Delete Task (Priority: P2)

**Goal**: Allow users to remove tasks from the list by ID (IDs not renumbered)

**Independent Test**: Add tasks, delete one, verify task removed and IDs unchanged

### Implementation for User Story 5

- [ ] T023 [US5] Implement delete_task CLI handler in src/cli/main.py
  - **Description**: Implement handle_delete_task() that: prompts for task ID, validates numeric ID and existence, calls TodoService.delete_task(), displays confirmation with task ID or error (not found). IDs are NOT renumbered per FR-012.
  - **Preconditions**: T006, T007 complete
  - **Expected Output**: User can delete tasks, IDs not renumbered
  - **Artifacts Modified**: src/cli/main.py
  - **References**: spec.md:User Story 5, plan.md:Delete Task Flow, spec.md:FR-006, FR-009, FR-012, FR-051

- [ ] T024 [US5] Create integration tests for Delete Task in tests/integration/test_cli_integration.py
  - **Description**: Write tests for: delete_task_valid, delete_task_not_found (error), delete_task_non_reusable_id (verify ID not reused after new add), delete_task_id_sequence (gaps remain after deletion).
  - **Preconditions**: T023 complete
  - **Expected Output**: All delete scenarios validated, ID non-reuse confirmed
  - **Artifacts Modified**: tests/integration/test_cli_integration.py
  - **References**: spec.md:User Story 5 Acceptance Scenarios

**Checkpoint**: User Stories 1-5 are all independently functional

---

## Phase 8: User Story 6 - Search Tasks (Priority: P2)

**Goal**: Allow users to search tasks by keyword across title, description, and tags (case-insensitive)

**Independent Test**: Add tasks with various fields, search for keywords, verify only matching tasks displayed

### Implementation for User Story 6

- [ ] T025 [US6] Implement search_tasks CLI handler in src/cli/main.py
  - **Description**: Implement handle_search_tasks() that: prompts for keyword, validates not empty/whitespace, calls TodoService.search_tasks(keyword) which searches title/description/tags case-insensitively, displays matching tasks or "No tasks found matching '[keyword]'" message.
  - **Preconditions**: T006 complete (TodoService.search_tasks method)
  - **Expected Output**: User can search and see matching tasks
  - **Artifacts Modified**: src/cli/main.py
  - **References**: spec.md:User Story 6, plan.md:Keyword Search Flow, spec.md:FR-026, FR-027, FR-028, FR-029, FR-030, FR-031

- [ ] T026 [US6] Create integration tests for Search Tasks in tests/integration/test_cli_integration.py
  - **Description**: Write tests for: search_by_title, search_by_description, search_by_tag, search_case_insensitive, search_multiple_fields, search_no_matches (error), search_empty_keyword (error).
  - **Preconditions**: T025 complete
  - **Expected Output**: All search scenarios validated with 100% accuracy
  - **Artifacts Modified**: tests/integration/test_cli_integration.py
  - **References**: spec.md:User Story 6 Acceptance Scenarios, spec.md:SC-012

**Checkpoint**: User Stories 1-6 are all independently functional

---

## Phase 9: User Story 7 - Filter Tasks (Priority: P2)

**Goal**: Allow users to filter tasks by single criterion (status, priority, or tag)

**Independent Test**: Add tasks with various statuses/priorities/tags, apply filters, verify only matching tasks displayed, verify clear filter works

### Implementation for User Story 7

- [ ] T027 [US7] Implement filter_tasks CLI handler in src/cli/main.py
  - **Description**: Implement handle_filter_tasks() that: displays filter menu (1. By Status, 2. By Priority, 3. By Tag, 4. Clear Filter, 5. Back), gets user choice, prompts for filter value, calls TodoService.filter_tasks() with appropriate criteria, updates current filter. Clear filter shows all tasks again.
  - **Preconditions**: T006 complete (TodoService.filter_tasks method)
  - **Expected Output**: User can filter by status/priority/tag and clear filter
  - **Artifacts Modified**: src/cli/main.py
  - **References**: spec.md:User Story 7, plan.md:Single-Filter Application Logic, spec.md:FR-032, FR-033, FR-034, FR-035, FR-036, FR-037, FR-038

- [ ] T028 [US7] Create integration tests for Filter Tasks in tests/integration/test_cli_integration.py
  - **Description**: Write tests for: filter_by_status_incomplete, filter_by_status_complete, filter_by_priority_high, filter_by_priority_medium, filter_by_priority_low, filter_by_tag, filter_no_matches (error), filter_clear_filter (shows all), filter_case_insensitive_tag.
  - **Preconditions**: T027 complete
  - **Expected Output**: All filter scenarios validated with 100% accuracy
  - **Artifacts Modified**: tests/integration/test_cli_integration.py
  - **References**: spec.md:User Story 7 Acceptance Scenarios, spec.md:SC-013

**Checkpoint**: User Stories 1-7 are all independently functional

---

## Phase 10: User Story 8 - Sort Tasks (Priority: P3)

**Goal**: Allow users to change display order (alphabetical, priority, creation order - display-time only)

**Independent Test**: Add tasks with various titles/priorities, change sort options, verify correct order, verify sort resets on restart

### Implementation for User Story 8

- [ ] T029 [US8] Implement sort_tasks CLI handler in src/cli/main.py
  - **Description**: Implement handle_sort_tasks() that: displays sort menu (1. Alphabetical, 2. Priority, 3. Creation Order, 4. Back), gets user choice, calls TodoService.sort_tasks() with appropriate criteria. Sort is display-time only, resets on restart per FR-044.
  - **Preconditions**: T006 complete (TodoService.sort_tasks method)
  - **Expected Output**: User can change sort order, affects view display
  - **Artifacts Modified**: src/cli/main.py
  - **References**: spec.md:User Story 8, plan.md:Sorting Logic (Display-Time Only), spec.md:FR-039, FR-040, FR-041, FR-042, FR-043, FR-044

- [ ] T030 [US8] Create integration tests for Sort Tasks in tests/integration/test_cli_integration.py
  - **Description**: Write tests for: sort_alphabetical (A-Z, case-insensitive), sort_priority (High > Medium > Low, stable within priority), sort_creation_order (oldest first), sort_persists_across_views (sort affects view only).
  - **Preconditions**: T029 complete
  - **Expected Output**: All sort scenarios validated, correct order verified
  - **Artifacts Modified**: tests/integration/test_cli_integration.py
  - **References**: spec.md:User Story 8 Acceptance Scenarios, spec.md:SC-014

**Checkpoint**: All 8 user stories are independently functional

---

## Phase 11: Polish & Cross-Cutting Concerns

**Purpose**: Validation and integration testing across all features

- [ ] T031 Run all tests to verify complete functionality
  - **Description**: Execute `pytest -v` from project root, verify all tests pass
  - **Preconditions**: All implementation tasks complete
  - **Expected Output**: All tests pass with full feature coverage
  - **References**: quickstart.md:Testing section, spec.md:Success Criteria

- [ ] T032 Validate all success criteria from spec.md
  - **Description**: Manual verification: SC-001 (add <15s), SC-002 (view <5s for 100 tasks), SC-003 (mark complete/incomplete <10s), SC-004 (update <15s), SC-005 (delete <10s), SC-006 (search <10s), SC-007 (filter <5s), SC-008 (sort <3s), SC-009 (100% errors clear), SC-010 (100% successes confirm), SC-011 (full cycle <90s), SC-012 (search accuracy), SC-013 (filter accuracy), SC-014 (sort order).
  - **Preconditions**: T031 complete
  - **Expected Output**: All success criteria documented as passed
  - **References**: spec.md:Success Criteria section

---

## Dependencies & Execution Order

### Phase Dependencies

| Phase | Depends On | Description |
|-------|------------|-------------|
| Phase 1: Setup | None | Can start immediately |
| Phase 2: Foundational | Phase 1 | BLOCKS all user stories |
| Phase 3-10: User Stories | Phase 2 | All depend on foundational |
| Phase 11: Polish | Phases 3-10 | All features complete |

### User Story Dependencies

| Story | Priority | Depends On | Can Run In Parallel With |
|-------|----------|------------|--------------------------|
| US1: Add Task | P1 | Phase 2 | US2, US3, US4, US5, US6, US7, US8 |
| US2: View List | P1 | Phase 2 | US1, US3, US4, US5, US6, US7, US8 |
| US3: Mark Complete/Incomplete | P1 | Phase 2 | US1, US2, US4, US5, US6, US7, US8 |
| US4: Update Task | P2 | Phase 2 | US1, US2, US3, US5, US6, US7, US8 |
| US5: Delete Task | P2 | Phase 2 | US1, US2, US3, US4, US6, US7, US8 |
| US6: Search Tasks | P2 | Phase 2 | US1, US2, US3, US4, US5, US7, US8 |
| US7: Filter Tasks | P2 | Phase 2 | US1, US2, US3, US4, US5, US6, US8 |
| US8: Sort Tasks | P3 | Phase 2 | US1, US2, US3, US4, US5, US6, US7 |

### Within Each User Story

1. CLI handler implementation
2. Integration tests for that story

### Parallel Opportunities

| Group | Tasks | Can Run In Parallel |
|-------|-------|---------------------|
| Setup | T001, T002, T003 | Yes |
| Foundational Models | T004, T005 | Yes (after Setup) |
| Foundational Service | T006 | After T004, T005 |
| Foundational CLI | T007, T008, T009 | After Setup |
| Foundational Tests | T010, T011, T012 | After their implementations |
| User Story Handlers | T013, T014, T016, T018, T019, T021, T023, T025, T027, T029 | After Phase 2 |
| User Story Tests | T015, T017, T020, T022, T024, T026, T028, T030 | After handler implementation |

---

## Implementation Strategy

### MVP First (User Stories 1+2 Only)

1. Complete Phase 1: Setup (T001-T003)
2. Complete Phase 2: Foundational (T004-T012)
3. Complete Phase 3: User Story 1 (T013-T015)
4. Complete Phase 4: User Story 2 (T016-T017)
5. **STOP and VALIDATE**: Test Add + View tasks
6. Run pytest to verify all tests pass

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready (T001-T012)
2. Add US1 → Test independently → MVP with Add Task (T013-T015)
3. Add US2 → Test independently → Add+View (T016-T017)
4. Add US3 → Test independently → Toggle status (T018-T020)
5. Add US4 → Test independently → Update tasks (T021-T022)
6. Add US5 → Test independently → Delete tasks (T023-T024)
7. Add US6 → Test independently → Search (T025-T026)
8. Add US7 → Test independently → Filter (T027-T028)
9. Add US8 → Test independently → Sort (T029-T030)
10. Complete Polish → Full Phase I delivery (T031-T032)

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together (T001-T012)
2. Once Foundational is done:
   - Developer A: US1 (T013-T015)
   - Developer B: US2 (T016-T017)
   - Developer C: US3 (T018-T020)
   - Developer D: US4 (T021-T022)
   - Developer E: US5 (T023-T024)
   - Developer F: US6 (T025-T026)
   - Developer G: US7 (T027-T028)
   - Developer H: US8 (T029-T030)
3. All handlers integrate independently via shared TodoService

---

## Task Summary

| Phase | User Story | Tasks | Parallelizable |
|-------|------------|-------|----------------|
| Phase 1 | Setup | T001-T003 | T001, T002, T003 |
| Phase 2 | Foundational | T004-T012 | T004+T005, T010+T011+T012 |
| Phase 3 | US1: Add Task | T013-T015 | T013, T014 |
| Phase 4 | US2: View List | T016-T017 | T016 |
| Phase 5 | US3: Mark Complete | T018-T020 | T018, T019 |
| Phase 6 | US4: Update Task | T021-T022 | T021 |
| Phase 7 | US5: Delete Task | T023-T024 | T023 |
| Phase 8 | US6: Search | T025-T026 | T025 |
| Phase 9 | US7: Filter | T027-T028 | T027 |
| Phase 10 | US8: Sort | T029-T030 | T029 |
| Phase 11 | Polish | T031-T032 | - |

**Total Tasks**: 32
**MVP Tasks (Phases 1-4)**: 17 tasks
**Full Implementation**: All 32 tasks

---

## Notes

- [P] marker indicates tasks that can run in parallel (different files, no dependencies on incomplete tasks)
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Run tests after each logical group of tasks
- Stop at any checkpoint to validate story independently
- All user stories depend on Foundational phase but are independent of each other
- All handler functions integrate through shared TodoService instance in main loop
- Sort is display-time only, does not persist across restarts
- Filter persists until cleared, affects all view operations
- Search is ad-hoc, does not change filter state
