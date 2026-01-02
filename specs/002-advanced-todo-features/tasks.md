# Tasks: Advanced Todo Features

**Feature**: 002-advanced-todo-features
**Created**: 2026-01-02
**Input**: Design documents from `/specs/002-advanced-todo-features/`
**Prerequisites**: plan.md (complete), spec.md (complete), data-model.md (complete)

**Tests**: Not explicitly requested - unit tests will be added in polish phase

**Organization**: Tasks grouped by user story to enable independent implementation and testing

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies on incomplete tasks)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: No changes needed - Phase I structure already complete

**Status**: SKIPPED - All directories and configuration already exist from Phase I

- [ ] T000 N/A Project structure already exists (src/models/, src/services/, src/cli/, src/lib/, tests/)
- [ ] T000 N/A pytest.ini already configured from Phase I
- [ ] T000 N/A All Phase I dependencies already installed

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

### New Enum: RecurrencePattern

- [ ] T001 Create RecurrencePattern enum in src/models/enums.py with values: NONE, DAILY, WEEKLY, MONTHLY

### Extended Task Data Model

- [ ] T002 Add new fields to Task class in src/models/task.py:
  - due_date: Optional[datetime] = None
  - reminder_time: Optional[datetime] = None
  - reminder_acknowledged: bool = False
  - is_recurring: bool = False
  - recurrence_pattern: RecurrencePattern = RecurrencePattern.NONE
  - original_task_id: Optional[int] = None

- [ ] T003 Add derived properties to Task class in src/models/task.py:
  - is_overdue() -> bool
  - has_pending_reminder() -> bool
  - is_recurring_instance() -> bool

- [ ] T004 Update Task.to_dict() in src/models/task.py to include all new fields

### Time Utilities Module

- [ ] T005 Create src/lib/time_utils.py with functions:
  - parse_date_input(date_str: str) -> Optional[datetime]
  - parse_datetime_input(dt_str: str) -> Optional[datetime]
  - is_overdue(due_date: Optional[datetime]) -> bool
  - is_due_today(due_date: Optional[datetime]) -> bool
  - is_upcoming(due_date: Optional[datetime]) -> bool
  - has_no_due_date(due_date: Optional[datetime]) -> bool
  - calculate_next_due_date(current_due_date: datetime, pattern: RecurrencePattern) -> datetime

### Update Validators

- [ ] T006 Add validate_due_date(date_str: str) -> Tuple[bool, Optional[datetime], str] in src/lib/validators.py
- [ ] T007 Add validate_reminder(reminder_time: datetime, due_date: Optional[datetime]) -> Tuple[bool, str] in src/lib/validators.py

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Setting Task Due Dates (Priority: P1) 🎯 MVP

**Goal**: Users can add, edit, remove, and view due dates on tasks

**Independent Test**: Create a task with a due date, verify it displays correctly, edit the due date, confirm the update persists

### Service Layer - Due Date Operations

- [ ] T008 [US1] Add due_date parameter to TodoService.add_task() in src/services/todo_service.py
- [ ] T009 [US1] Implement set_task_due_date(task_id: int, due_date: Optional[datetime]) in src/services/todo_service.py
- [ ] T010 [US1] Update update_task() to accept optional due_date parameter in src/services/todo_service.py
- [ ] T011 [US1] Add filter_by_due_date_status(status: str) method in src/services/todo_service.py (supports: overdue, today, upcoming, none)
- [ ] T012 [US1] Add sort_by_due_date() method in src/services/todo_service.py

### CLI - Due Date Input

- [ ] T013 [US1] Create get_due_date_input() function in src/cli/input.py (accepts YYYY-MM-DD or YYYY-MM-DD HH:MM)
- [ ] T014 [US1] Update handle_add_task() to prompt for due date in src/cli/main.py

### CLI - Due Date Menu

- [ ] T015 [US1] Add menu option "Set due date" (option 11) in src/cli/menu.py
- [ ] T016 [US1] Create handle_set_due_date() function in src/cli/main.py
- [ ] T017 [US1] Add due date to update submenu (option 5) in src/cli/menu.py

### CLI - Due Date Output

- [ ] T018 [US1] Create format_due_date() function in src/cli/output.py
- [ ] T019 [US1] Create format_overdue_warning() function in src/cli/output.py
- [ ] T020 [US1] Update display_tasks() to show due dates in src/cli/output.py

**Checkpoint**: User Story 1 complete - users can set, view, and edit due dates

---

## Phase 4: User Story 2 - Receiving Time-Based Reminders (Priority: P1)

**Goal**: Users can configure reminders and acknowledge them when triggered

**Independent Test**: Create a task with a due date and reminder, verify reminder shows when triggered, acknowledge it

### Service Layer - Reminder Operations

- [ ] T021 [US2] Add reminder_time parameter to TodoService.add_task() in src/services/todo_service.py
- [ ] T022 [US2] Implement set_task_reminder(task_id: int, reminder_time: Optional[datetime]) in src/services/todo_service.py
- [ ] T023 [US2] Implement acknowledge_reminder(task_id: int) in src/services/todo_service.py
- [ ] T024 [US2] Implement check_and_trigger_reminders() in src/services/todo_service.py
- [ ] T025 [US2] Implement get_tasks_with_pending_reminders() in src/services/todo_service.py
- [ ] T026 [US2] Update update_task() to accept optional reminder_time parameter in src/services/todo_service.py

### CLI - Reminder Input

- [ ] T027 [US2] Create get_reminder_input(due_date: Optional[datetime]) function in src/cli/input.py (accepts relative: 30m, 2h, 1d or absolute: YYYY-MM-DD HH:MM)

### CLI - Reminder Menu

- [ ] T028 [US2] Add menu option "Set reminder" (option 12) in src/cli/menu.py
- [ ] T029 [US2] Create handle_set_reminder() function in src/cli/main.py
- [ ] T030 [US2] Add menu option "Check reminders" (option 14) in src/cli/menu.py
- [ ] T031 [US2] Create handle_check_reminders() function in src/cli/main.py
- [ ] T032 [US2] Add reminder to update submenu (option 6) in src/cli/menu.py

### CLI - Reminder Output

- [ ] T033 [US2] Create format_reminder_status() function in src/cli/output.py
- [ ] T034 [US2] Create display_pending_reminders() function in src/cli/output.py
- [ ] T035 [US2] Update display_tasks() to show reminder indicators in src/cli/output.py

**Checkpoint**: User Story 2 complete - users can set and acknowledge reminders

---

## Phase 5: User Story 3 - Managing Recurring Tasks (Priority: P1)

**Goal**: Users can create recurring tasks that automatically generate new instances when completed

**Independent Test**: Create a recurring task, mark it complete, verify a new instance is created with the next due date

### Service Layer - Recurring Task Operations

- [ ] T036 [US3] Add is_recurring and recurrence_pattern parameters to TodoService.add_task() in src/services/todo_service.py
- [ ] T037 [US3] Implement set_recurrence(task_id: int, is_recurring: bool, pattern: RecurrencePattern) in src/services/todo_service.py
- [ ] T038 [US3] Implement calculate_next_due_date() helper in src/services/todo_service.py (handles daily, weekly, monthly with edge case: Jan 31 -> Feb 28)
- [ ] T039 [US3] Modify mark_complete() to detect recurring tasks and create new instances in src/services/todo_service.py
  - Return Tuple[Task, Optional[Task]] = (completed_task, new_instance)
  - Copy all attributes except id, status, reminder, reminder_acknowledged
  - Set original_task_id to parent task ID
- [ ] T040 [US3] Implement get_recurring_chain(original_task_id: int) in src/services/todo_service.py
- [ ] T041 [US3] Update update_task() to accept is_recurring and recurrence_pattern parameters in src/services/todo_service.py

### CLI - Recurrence Input

- [ ] T042 [US3] Create get_recurrence_choice() function in src/cli/input.py (options: Daily, Weekly, Monthly, None)

### CLI - Recurrence Menu

- [ ] T043 [US3] Add menu option "Manage recurrence" (option 13) in src/cli/menu.py
- [ ] T044 [US3] Create handle_manage_recurrence() function in src/cli/main.py
- [ ] T045 [US3] Add recurrence to update submenu (option 7) in src/cli/menu.py

### CLI - Recurrence Output

- [ ] T046 [US3] Create format_recurrence_status() function in src/cli/output.py
- [ ] T047 [US3] Update display_tasks() to show recurrence indicators in src/cli/output.py
- [ ] T048 [US3] Update handle_add_task() to prompt for recurrence option in src/cli/main.py

**Checkpoint**: User Story 3 complete - users can create and manage recurring tasks

---

## Phase 6: User Story 4 - Viewing Tasks with Time-Based Attributes (Priority: P2)

**Goal**: Users can filter and sort tasks by time-based attributes

**Independent Test**: View task list with time-based attributes visible, filter by due date status, sort by due date

### Service Layer - Enhanced Filter/Sort

- [ ] T049 [US4] Update filter_tasks() to accept due_date_status parameter in src/services/todo_service.py
- [ ] T050 [US4] Update sort_tasks() to accept "due_date" and "due_date_desc" in src/services/todo_service.py
- [ ] T051 [US4] Update get_display_tasks() to include due date indicators in src/services/todo_service.py
- [ ] T052 [US4] Add filter for has_pending_reminder in src/services/todo_service.py
- [ ] T053 [US4] Add filter for is_recurring in src/services/todo_service.py

### CLI - Enhanced Filter/Sort Options

- [ ] T054 [US4] Add filter options for due date status in src/cli/menu.py (Overdue, Due Today, Upcoming, No Due Date)
- [ ] T055 [US4] Add filter options for reminder status in src/cli/menu.py (Has Pending Reminder, No Reminder)
- [ ] T056 [US4] Add filter options for recurrence in src/cli/menu.py (Recurring, Non-Recurring)
- [ ] T057 [US4] Add sort options for due date in src/cli/menu.py (Due Date, Due Date Desc)
- [ ] T058 [US4] Update handle_filter_tasks() to support new filter types in src/cli/main.py
- [ ] T059 [US4] Update handle_sort_tasks() to support due date sort in src/cli/main.py

**Checkpoint**: User Story 4 complete - users can filter and sort by time attributes

---

## Phase 7: User Story 5 - Editing Recurrence Settings (Priority: P2)

**Goal**: Users can change recurrence patterns or disable recurrence on existing tasks

**Independent Test**: Change a task's recurrence pattern from daily to weekly, verify new instances follow the new pattern

### Service Layer - Recurrence Editing

- [ ] T060 [US5] Ensure set_recurrence() handles pattern changes correctly in src/services/todo_service.py
- [ ] T061 [US5] Update mark_complete() to use current recurrence_pattern when creating new instance in src/services/todo_service.py

### CLI - Recurrence Editing

- [ ] T062 [US5] Update handle_manage_recurrence() to allow changing patterns in src/cli/main.py
- [ ] T063 [US5] Update handle_update_task() to support recurrence pattern changes in src/cli/main.py

**Checkpoint**: User Story 5 complete - users can edit recurrence settings

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

### Validation and Error Handling

- [ ] T064 [P] Add comprehensive error handling for all new service methods in src/services/todo_service.py
- [ ] T065 [P] Add user-friendly error messages for all CLI handlers in src/cli/main.py

### Display Enhancements

- [ ] T066 [P] Update task list header to show current filter/sort status in src/cli/output.py
- [ ] T067 [P] Enhance task detail view to show all time-based attributes in src/cli/output.py

### Constants and Formatting

- [ ] T068 [P] Add date/time format constants in src/cli/constants.py (DATE_FORMAT, DATETIME_FORMAT, DISPLAY_DATE_FORMAT)
- [ ] T069 [P] Add reminder symbols (🔔) and overdue symbols (⚠) in src/cli/constants.py
- [ ] T070 [P] Add recurrence symbols (↻) in src/cli/constants.py

### Backward Compatibility

- [ ] T071 [P] Verify all Phase I tests still pass (run pytest)
- [ ] T072 [P] Test that existing add_task() calls without new params still work
- [ ] T073 [P] Test that existing update_task() calls without new params still work

### Edge Case Testing

- [ ] T074 [P] Test monthly edge case (Jan 31 -> Feb 28)
- [ ] T075 [P] Test past due dates are marked overdue
- [ ] T076 [P] Test reminder with no due date shows error
- [ ] T077 [P] Test reminder after due date shows error

### Performance Validation

- [ ] T078 [P] Verify set due date < 5 seconds (SC-001)
- [ ] T079 [P] Verify configure reminder < 10 seconds (SC-002)
- [ ] T080 [P] Verify recurring completion < 2 seconds (SC-004)
- [ ] T081 [P] Verify sort by due date < 3 seconds (SC-006)

### Unit Tests (Add to existing test files)

- [ ] T082 [P] Add tests for RecurrencePattern enum in tests/unit/test_task_model.py
- [ ] T083 [P] Add tests for new Task fields and derived properties in tests/unit/test_task_model.py
- [ ] T084 [P] Add tests for time_utils functions in tests/unit/test_time_utils.py (new file)
- [ ] T085 [P] Add tests for due date operations in tests/unit/test_todo_service.py
- [ ] T086 [P] Add tests for reminder operations in tests/unit/test_todo_service.py
- [ ] T087 [P] Add tests for recurring task operations in tests/unit/test_todo_service.py
- [ ] T088 [P] Add tests for filter/sort by due date in tests/unit/test_todo_service.py

### Integration Tests

- [ ] T089 [P] Add integration test for complete due date workflow in tests/integration/test_cli_integration.py
- [ ] T090 [P] Add integration test for complete reminder workflow in tests/integration/test_cli_integration.py
- [ ] T091 [P] Add integration test for complete recurring task workflow in tests/integration/test_cli_integration.py

**Checkpoint**: Polish complete - all features working, tests passing, performance validated

---

## Dependencies & Execution Order

### Phase Dependencies

- **Phase 1 (Setup)**: SKIPPED - Already complete from Phase I
- **Phase 2 (Foundational)**: No dependencies - Can start immediately, BLOCKS all user stories
- **Phase 3-7 (User Stories)**: All depend on Foundational phase completion
- **Phase 8 (Polish)**: Depends on all desired user stories being complete

### User Story Dependencies

| User Story | Priority | Dependencies | Can Start After |
|------------|----------|--------------|-----------------|
| US1: Due Dates | P1 | Foundational | Phase 2 |
| US2: Reminders | P1 | US1 (due dates required) | Phase 3 |
| US3: Recurring Tasks | P1 | US1 (due dates required) | Phase 3 |
| US4: Viewing Tasks | P2 | US1, US2, US3 | Phase 5 |
| US5: Editing Recurrence | P2 | US3 | Phase 5 |

### Within Each User Story

- Models (Task fields, enums) before Services
- Services before CLI
- Core implementation before error handling
- Story complete before moving to next story

---

## Parallel Opportunities

### Within Phase 2 (Foundational)

Tasks T001-T007 can run in parallel:
- T001 (enum) is independent
- T002-T004 (Task model) are sequential (T002 before T003 before T004)
- T005 (time_utils) is independent
- T006-T007 (validators) can run in parallel with T005

### Within User Story 1

Tasks T008-T020:
- T008-T012 (service layer) are sequential
- T013-T014 (input) can run in parallel with T015-T016 (menu)
- T017-T020 (output) can run in parallel with T013-T016

### Within User Story 2

Tasks T021-T035:
- T021-T026 (service layer) are sequential
- T027 (input) is independent
- T028-T032 (menu) can run in parallel with T027
- T033-T035 (output) can run in parallel with T027-T032

### Within User Story 3

Tasks T036-T048:
- T036-T041 (service layer) are sequential
- T042 (input) is independent
- T043-T045 (menu) can run in parallel with T042
- T046-T048 (output) can run in parallel with T042-T045

### Cross-Story Parallelization

Once Phase 2 is complete:
- US1 and US3 can start in parallel (both depend only on Phase 2)
- US2 can start after US1 is complete (depends on due dates)
- US4 and US5 can start after US3 is complete (depend on recurring tasks)

---

## Parallel Example: User Story 1

```bash
# Run service layer tasks sequentially (dependencies):
T008 [US1] Add due_date parameter to add_task()
T009 [US1] Implement set_task_due_date()
T010 [US1] Update update_task()
T011 [US1] Add filter_by_due_date_status()
T012 [US1] Add sort_by_due_date()

# Run CLI input and menu in parallel:
T013 [US1] Create get_due_date_input()
T015 [US1] Add menu option "Set due date"
T014 [US1] Update handle_add_task() to prompt for due date
T016 [US1] Create handle_set_due_date()
T017 [US1] Add due date to update submenu

# Run CLI output tasks in parallel:
T018 [US1] Create format_due_date()
T019 [US1] Create format_overdue_warning()
T020 [US1] Update display_tasks() to show due dates
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
2. Complete Phase 3: User Story 1 (Due Dates)
3. **STOP and VALIDATE**: Test due date functionality independently
4. Deploy/demo if ready

### Incremental Delivery

1. Complete Phase 2 → Foundation ready
2. Add US1 → Test independently → Deploy/Demo (MVP with due dates!)
3. Add US2 → Test independently → Deploy/Demo (adds reminders)
4. Add US3 → Test independently → Deploy/Demo (adds recurring tasks)
5. Add US4 → Test independently → Deploy/Demo (adds filtering/sorting)
6. Add US5 → Test independently → Deploy/Demo (adds recurrence editing)
7. Complete Phase 8 → Polish and validate

### Parallel Team Strategy

With multiple developers:

1. Team completes Phase 2 together
2. Once Phase 2 is done:
   - Developer A: User Story 1 (Due Dates)
   - Developer B: User Story 3 (Recurring Tasks)
3. After US1 complete:
   - Developer A: User Story 2 (Reminders)
4. After US3 complete:
   - Developer B: User Story 4 (Viewing) + User Story 5 (Editing)
5. Team completes Phase 8 together

---

## Summary

| Metric | Count |
|--------|-------|
| Total Tasks | 91 |
| Phase 2 (Foundational) | 7 tasks |
| Phase 3 (US1 - Due Dates) | 13 tasks |
| Phase 4 (US2 - Reminders) | 15 tasks |
| Phase 5 (US3 - Recurring) | 13 tasks |
| Phase 6 (US4 - Viewing) | 11 tasks |
| Phase 7 (US5 - Editing) | 4 tasks |
| Phase 8 (Polish) | 28 tasks |

**MVP Scope**: Phases 2 + 3 = 20 tasks (Due Dates only)
**Full Feature**: All 91 tasks (all 5 user stories + polish)

---

## Notes

- [P] tasks = different files, no dependencies on incomplete tasks
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
