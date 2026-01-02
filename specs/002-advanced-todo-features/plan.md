# Technical Plan: Advanced Todo Features

**Feature**: 002-advanced-todo-features
**Created**: 2026-01-02
**Status**: Ready for Implementation
**Base**: Phase I (001-basic-cli-todo)

## 1. Upgrade Strategy

### Guiding Principle
All Phase I features remain unchanged. Phase II adds time-based intelligence as optional extensions that don't affect existing workflows.

### Phased Implementation Approach

**Phase 2.1 - Foundation (Week 1)**
- Extend Task data model with new fields
- Add RecurrencePattern enum
- Create time_utils module for date parsing/calculations
- Update validators for date/time input
- All Phase I tests continue to pass

**Phase 2.2 - Service Layer (Week 2)**
- Extend TodoService with new CRUD operations
- Implement recurring task completion logic
- Add filter/sort by due date capabilities
- Maintain backward compatibility on existing methods

**Phase 2.3 - CLI Integration (Week 3)**
- Add new menu options (due date, reminder, recurrence, check reminders)
- Update task creation flow with optional time fields
- Extend update menu with time-based options
- Enhance list display with time indicators

**Phase 2.4 - Polish (Week 4)**
- Edge case testing (DST, month-end, past dates)
- Integration testing of complete workflows
- Performance verification (all < 5 second requirements)

### Backward Compatibility Guarantee

| Aspect | How Preserved |
|--------|---------------|
| Task creation | New params are optional with defaults |
| Task display | Existing fields unchanged, new fields appended |
| Filter/sort | Existing options work, new options added |
| API calls | Existing method signatures work unchanged |

### Migration Path for Users

No explicit migration needed:
- Existing in-memory tasks get new fields with defaults
- Users can optionally add due dates/reminders
- No data loss or conversion required

## 2. Extended Task Data Model Strategy

### Field Addition Philosophy

All new fields use sensible defaults that maintain existing behavior:

```python
# Default values ensure backward compatibility
due_date: Optional[datetime] = None           # No deadline = original behavior
reminder_time: Optional[datetime] = None      # No reminder = original behavior
reminder_acknowledged: bool = False           # Ignored when no reminder
is_recurring: bool = False                    # Non-recurring = original behavior
recurrence_pattern: RecurrencePattern = NONE  # No pattern = original behavior
original_task_id: Optional[int] = None        # No parent = original behavior
```

### Storage Implications

- In-memory only, no persistence changes
- Single Task dataclass, no inheritance needed
- Derived properties computed on-demand (no storage overhead)

### Type Safety Approach

- `Optional[datetime]` handles null/missing values
- `RecurrencePattern` enum prevents invalid pattern values
- Boolean flags for binary states (is_recurring, reminder_acknowledged)
- `original_task_id` is purely informational for display

### Display Logic Hierarchy

When showing task details, time-based fields display in order:
1. Due date (if present)
2. Recurrence pattern (if is_recurring)
3. Reminder status (if reminder_time present and pending)

## 3. Recurring Task Handling Logic

### Completion Flow

```
User marks task complete
    ↓
Check is_recurring flag
    ↓
    ├─ FALSE → Mark complete, no new task
    └─ TRUE → Calculate next due date
              ↓
              Create new Task instance
              ↓
              Copy all attributes EXCEPT:
              - id (new sequential)
              - status (INCOMPLETE)
              - reminder (cleared)
              - reminder_acknowledged (False)
              ↓
              Set original_task_id to parent.id
              ↓
              Return both: (completed_task, new_instance)
```

### Due Date Calculation

**Daily Pattern**:
```
next_due = current_due + timedelta(days=1)
```

**Weekly Pattern**:
```
next_due = current_due + timedelta(weeks=1)
```

**Monthly Pattern**:
```
# Basic case: same day next month
next_month = current_month + 1
next_year = current_year + (current_month == 12 ? 1 : 0)
next_day = min(current_day, days_in(next_month, next_year))
next_due = datetime(next_year, next_month, next_day, hour, minute)

# Edge case: Jan 31 -> Feb
# Feb has 28 days (non-leap) or 29 (leap)
# Result: Feb 28 or Feb 29
```

### New Instance Attributes

When creating a recurring instance:

| Field | Value | Reason |
|-------|-------|--------|
| id | Next sequential ID | Unique identifier |
| title | Copied | User's task title |
| description | Copied | User's description |
| priority | Copied | User's priority |
| tags | Copied | User's tags |
| status | INCOMPLETE | New task starts incomplete |
| due_date | Calculated next date | Advance by recurrence |
| reminder_time | None | User must reconfigure |
| reminder_acknowledged | False | N/A when no reminder |
| is_recurring | True | Inherits recurrence |
| recurrence_pattern | Copied | Same pattern |
| original_task_id | Parent.id | Links to chain |
| created_at | Now | New creation timestamp |

### History Preservation

- Completed tasks remain in task list (not deleted)
- Users can view history by filtering:
  - `original_task_id` = original's ID (all instances)
  - `status` = COMPLETE (all completed)
- No separate archive needed

## 4. Reminder Processing Strategy

### No-Background-Worker Design

Per spec constraint: "Reminder triggers only while application is running (no background service)"

Three complementary triggers ensure users see reminders:

**Trigger 1: Explicit Check**
- Menu option "Check reminders" triggers immediate check
- User-initiated when they remember

**Trigger 2: Implicit Check on List**
- Every task list display calls `check_and_trigger_reminders()`
- Reminders shown at top of list if any pending

**Trigger 3: Time-Based on Display**
- Tasks with pending reminders show visual indicator
- Updated on each list refresh

### Reminder Check Algorithm

```python
def check_and_trigger_reminders() -> List[Task]:
    pending = []
    for task in all_tasks:
        if (task.reminder_time is not None and
            not task.reminder_acknowledged and
            now() >= task.reminder_time):
            pending.append(task)
    return pending
```

### Reminder Acknowledgment

```
User sees pending reminder
    ↓
Selects "Acknowledge" option
    ↓
Sets task.reminder_acknowledged = True
    ↓
Reminder no longer shows as pending
    ↓
Can be reset if new reminder set later
```

### Reminder and Due Date Relationship

- Reminder can only be set if due_date exists
- Reminder must be before due_date
- If due_date is cleared, reminder is also cleared
- If due_date is moved, reminder validity is checked

## 5. Time-Based Task State Evaluation

### Overdue Detection

```python
def is_overdue(task: Task) -> bool:
    if task.due_date is None:
        return False  # No deadline = never overdue
    return now() > task.due_date
```

### Due Today Detection

```python
def is_due_today(task: Task) -> bool:
    if task.due_date is None:
        return False
    return task.due_date.date() == today().date()
```

### Upcoming Detection

```python
def is_upcoming(task: Task) -> bool:
    if task.due_date is None:
        return False
    return task.due_date.date() > today().date()
```

### No Due Date Detection

```python
def has_no_due_date(task: Task) -> bool:
    return task.due_date is None
```

### Filter Integration

Each state maps to a filter option:

| State | Filter Value | Definition |
|-------|--------------|------------|
| Overdue | `"overdue"` | due_date exists AND now > due_date |
| Today | `"today"` | due_date exists AND date portion = today |
| Upcoming | `"upcoming"` | due_date exists AND date portion > today |
| None | `"none"` | due_date is None |

### Sort Integration

Tasks sorted by due_date:
1. Tasks with due dates (ascending: earliest first)
2. Tasks without due dates (at end)

## 6. API/Interaction Flow Changes

### New Menu Options

Phase I had 10 options. Phase II adds 4:

| # | Option | Purpose |
|---|--------|---------|
| 11 | Set due date | Add/edit/clear task deadline |
| 12 | Set reminder | Configure reminder for task |
| 13 | Manage recurrence | Enable/disable/set recurrence pattern |
| 14 | Check reminders | View and acknowledge pending reminders |

### Extended Add Task Flow

```
Original Phase I flow:
1. Title → 2. Description → 3. Priority → 4. Tags → 5. Create

Extended Phase II flow:
1. Title → 2. Description → 3. Priority → 4. Tags
   → 5. Due date (optional) → 6. Reminder (if due date)
   → 7. Recurrence (optional) → 8. Create
```

### Extended Update Task Flow

New submenu options for time-based fields:

```
Update Task - Choose field:
1. Title
2. Description
3. Priority
4. Tags
5. Due date      ← NEW
6. Reminder      ← NEW
7. Recurrence    ← NEW
8. Cancel
```

### Extended List Display

**Header changes**:
- Sort options add "Due date" and "Due date (desc)"
- Filter options add due date status and reminder status

**Task row changes**:
```
Original: [ ] #1 High Task title  [work]

Extended: [ ] #1 High Task title  [work]
                 Due: Jan 15  ↻ Weekly  ⚠ OVERDUE
```

### Extended Filter Options

New filter categories:

| Filter Type | Values |
|-------------|--------|
| Due date status | All / Overdue / Due today / Upcoming / No due date |
| Reminder status | All / Has pending reminder / No reminder |
| Recurrence | All / Recurring / Non-recurring |

## 7. Error Handling and Validation

### Input Validation Rules

| Field | Validation | Error Message |
|-------|------------|---------------|
| due_date | Format: YYYY-MM-DD or YYYY-MM-DD HH:MM | "Invalid date format. Use YYYY-MM-DD or YYYY-MM-DD HH:MM" |
| due_date | Must be parseable datetime | "Could not parse date. Please try again." |
| reminder_time | Must be before due_date (if exists) | "Reminder must be before the due date" |
| reminder_time | Due date must exist first | "Set a due date before adding a reminder" |
| recurrence | Pattern requires is_recurring=True | "Enable recurrence to set a pattern" |

### Runtime Error Handling

| Condition | Handler | User Message |
|-----------|---------|--------------|
| Task ID not found | ValueError → catch → display | "Task #5 not found" |
| Task already complete (set reminder) | ValueError → catch → display | "Cannot set reminder on completed task" |
| Reminder already acknowledged (set new) | ValueError → catch → display | "Clear existing reminder before setting new one" |
| Invalid recurrence pattern | ValueError → catch → display | "Invalid recurrence pattern" |
| Monthly day overflow | Auto-adjust | (Silent, uses last valid day) |

### Edge Case Handling

**Past due date**: Accepted, task marked overdue
- Behavior: Task is valid, shows "OVERDUE" indicator
- User can still edit, complete, delete

**Past reminder**: Accepted if not yet acknowledged
- Behavior: Shows as pending immediately
- Can be acknowledged normally

**Monthly edge case (Jan 31 → Feb)**: Auto-adjust
- Behavior: Feb 28 (or 29 in leap year)
- No user notification needed (predictable)

**Reminder after due date**: Reject with error
- Behavior: "Reminder must be before the due date"

**No due date, set reminder**: Reject with prompt
- Behavior: "Please set a due date first"

**Complete task with pending reminder**: Allow
- Behavior: Task marked complete, reminder still shows
- User can acknowledge reminder on completed task

## 8. Separation of Responsibilities

### Layer Boundaries

```
┌─────────────────────────────────────┐
│           CLI Layer                 │
│   (src/cli/)                        │
│   - User interaction                │
│   - Input parsing/formatting        │
│   - Display logic                   │
│   - Menu navigation                 │
└─────────────────────────────────────┘
                ↓
┌─────────────────────────────────────┐
│         Service Layer               │
│   (src/services/)                   │
│   - Business logic                  │
│   - Task CRUD operations            │
│   - Filter/sort orchestration       │
│   - Recurrence calculation          │
│   - Reminder triggering             │
└─────────────────────────────────────┘
                ↓
┌─────────────────────────────────────┐
│         Model Layer                 │
│   (src/models/)                     │
│   - Task data entity                │
│   - Priority/Status enums           │
│   - RecurrencePattern enum          │
│   - Validation rules                │
│   - Derived properties              │
└─────────────────────────────────────┘
                ↓
┌─────────────────────────────────────┐
│          Library Layer              │
│   (src/lib/)                        │
│   - Date/time parsing               │
│   - Date calculation utilities      │
│   - Input validators                │
│   - Tag parsing                     │
└─────────────────────────────────────┘
```

### Specific Responsibilities

**Model Layer (task.py)**:
- Task dataclass definition
- Field defaults
- Validation logic (`__post_init__`)
- Derived properties (is_overdue, has_pending_reminder)

**Model Layer (enums.py - NEW)**:
- Priority (existing)
- Status (existing)
- RecurrencePattern (NEW)

**Service Layer (todo_service.py)**:
- All CRUD operations
- Filter/sort logic
- Recurrence logic (calculate_next_due_date)
- Reminder check (check_and_trigger_reminders)
- Task completion with recurrence handling

**Library Layer (time_utils.py - NEW)**:
- parse_date_input()
- parse_datetime_input()
- is_overdue()
- is_due_today()
- calculate_next_due_date() [delegated from service]

**Library Layer (validators.py)**:
- validate_title() (existing)
- parse_tags() (existing)
- validate_due_date() (NEW)
- validate_reminder() (NEW)

**CLI Layer (input.py)**:
- get_task_id() (existing)
- get_due_date_input() (NEW)
- get_reminder_input() (NEW)
- get_recurrence_choice() (NEW)

**CLI Layer (output.py)**:
- format_task_list() (enhanced)
- format_due_date() (NEW)
- display_reminder_notification() (NEW)

**CLI Layer (menu.py)**:
- display_main_menu() (extended)
- display_filter_options() (extended)
- display_sort_options() (extended)

### Testing Boundaries

| Layer | Test File | What's Tested |
|-------|-----------|---------------|
| Model | test_task.py | Task creation, validation, derived properties |
| Service | test_todo_service.py | CRUD, filter, sort, recurrence logic |
| Library | test_validators.py | Input parsing, validation |
| Library | test_time_utils.py | Date calculations |
| CLI | test_cli_input.py | Input functions |
| CLI | test_cli_output.py | Formatting functions |
| Integration | test_cli_integration.py | End-to-end workflows |

### No Cross-Layer Dependencies

- CLI never imports time_utils directly; uses service
- Service never imports CLI modules
- Models are pure data, no business logic
- Library utilities are stateless and reusable
