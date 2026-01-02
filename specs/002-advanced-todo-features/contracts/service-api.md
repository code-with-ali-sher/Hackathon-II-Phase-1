# Service Layer API Contracts

**Feature**: 002-advanced-todo-features
**Created**: 2026-01-02

## Service: TodoService

All methods maintain backward compatibility with Phase I.

### New Methods

#### `set_task_due_date(task_id: int, due_date: Optional[datetime]) -> Task`

Set or clear the due date for a task.

| Parameter | Type | Description |
|-----------|------|-------------|
| task_id | int | Unique task identifier |
| due_date | Optional[datetime] | Due date/time or None to clear |

| Response | Type | Description |
|----------|------|-------------|
| Task | Task | Updated task object |

| Errors | Condition |
|--------|-----------|
| ValueError | task_id not found |

---

#### `set_task_reminder(task_id: int, reminder_time: Optional[datetime]) -> Task`

Set or clear the reminder time for a task.

| Parameter | Type | Description |
|-----------|------|-------------|
| task_id | int | Unique task identifier |
| reminder_time | Optional[datetime] | Reminder trigger time or None to clear |

| Response | Type | Description |
|----------|------|-------------|
| Task | Task | Updated task object |

| Errors | Condition |
|--------|-----------|
| ValueError | task_id not found |
| ValueError | reminder_time is after task.due_date (if due_date exists) |

**Note**: Automatically resets `reminder_acknowledged` to False when reminder is set.

---

#### `acknowledge_reminder(task_id: int) -> Task`

Mark a reminder as acknowledged/dismissed.

| Parameter | Type | Description |
|-----------|------|-------------|
| task_id | int | Unique task identifier |

| Response | Type | Description |
|----------|------|-------------|
| Task | Task | Updated task object |

| Errors | Condition |
|--------|-----------|
| ValueError | task_id not found |
| ValueError | task has no reminder set |

---

#### `set_recurrence(task_id: int, is_recurring: bool, pattern: RecurrencePattern) -> Task`

Configure recurrence settings for a task.

| Parameter | Type | Description |
|-----------|------|-------------|
| task_id | int | Unique task identifier |
| is_recurring | bool | Whether task should recur |
| pattern | RecurrencePattern | Daily/Weekly/Monthly |

| Response | Type | Description |
|----------|------|-------------|
| Task | Task | Updated task object |

| Errors | Condition |
|--------|-----------|
| ValueError | task_id not found |
| ValueError | is_recurring=True but pattern is NONE |

---

#### `mark_complete(task_id: int) -> Tuple[Task, Optional[Task]]`

Mark a task as complete. If recurring, creates the next instance.

| Parameter | Type | Description |
|-----------|------|-------------|
| task_id | int | Unique task identifier |

| Response | Type | Description |
|----------|------|-------------|
| Tuple[Task, Optional[Task]] | (completed_task, new_instance) | New instance is None for non-recurring tasks |

| Errors | Condition |
|--------|-----------|
| ValueError | task_id not found |
| ValueError | task is already complete |

**Behavior**:
1. Marks current task as COMPLETE
2. If `is_recurring` is True:
   - Calculate next due date based on pattern
   - Create new Task with same title/description/priority/tags
   - Set `original_task_id` to current task's ID
   - Reset reminder/acknowledged flags on new instance
3. Return (completed_task, new_instance_or_None)

---

#### `calculate_next_due_date(current_due_date: datetime, pattern: RecurrencePattern) -> datetime`

Compute the next due date based on recurrence pattern.

| Parameter | Type | Description |
|-----------|------|-------------|
| current_due_date | datetime | Current or reference due date |
| pattern | RecurrencePattern | Daily/Weekly/Monthly |

| Response | Type | Description |
|----------|------|-------------|
| datetime | datetime | Next calculated due date |

**Edge Cases**:
- Monthly: If day doesn't exist in target month, use last day of month
- Example: Jan 31 -> Feb 28 (Feb has no 31st)

---

#### `filter_by_due_date_status(status: str) -> List[Task]`

Filter tasks by their due date state.

| Parameter | Type | Description |
|-----------|------|-------------|
| status | str | "overdue", "today", "upcoming", "none" |

| Response | Type | Description |
|----------|------|-------------|
| List[Task] | List[Task] | Filtered tasks |

**Definitions**:
- `overdue`: due_date exists and is in the past
- `today`: due_date exists and date portion equals current date
- `upcoming`: due_date exists and is in the future
- `none`: due_date is None

---

#### `sort_by_due_date(tasks: List[Task], ascending: bool = True) -> List[Task]`

Sort tasks by due date (tasks with no due date go last).

| Parameter | Type | Description |
|-----------|------|-------------|
| tasks | List[Task] | Tasks to sort |
| ascending | bool | True for earliest first, False for latest first |

| Response | Type | Description |
|----------|------|-------------|
| List[Task] | List[Task] | Sorted tasks |

---

#### `get_tasks_with_pending_reminders() -> List[Task]`

Get all tasks with reminders that have triggered but not been acknowledged.

| Response | Type | Description |
|----------|------|-------------|
| List[Task] | List[Task] | Tasks with pending reminders |

**Condition**: `reminder_time <= now AND NOT reminder_acknowledged`

---

#### `check_and_trigger_reminders() -> List[Task]`

Check all tasks and return those with pending reminders (for CLI display).

| Response | Type | Description |
|----------|------|-------------|
| List[Task] | List[Task] | Tasks with pending reminders to display |

---

### Modified Methods

#### `add_task(...) -> Task`

**New Parameters** (all optional, with defaults):

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| due_date | Optional[datetime] | None | Task deadline |
| reminder_time | Optional[datetime] | None | Reminder trigger |
| is_recurring | bool | False | Whether task recurs |
| recurrence_pattern | RecurrencePattern | RecurrencePattern.NONE | Recurrence frequency |

**Behavior**: If `is_recurring` is True, `recurrence_pattern` must not be NONE.

---

#### `update_task(...) -> Task`

**New Parameters** (all optional):

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| due_date | Optional[datetime] | None | New due date (None clears) |
| reminder_time | Optional[datetime] | None | New reminder time (None clears) |
| is_recurring | Optional[bool] | None | Recurrence toggle |
| recurrence_pattern | Optional[RecurrencePattern] | None | Recurrence frequency |

---

#### `filter_tasks(...) -> List[Task]`

**New Parameters**:

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| due_date_status | Optional[str] | None | "overdue"/"today"/"upcoming"/"none" |

---

#### `sort_tasks(...) -> List[Task]`

**New Sort Options**:
- `"due_date"` - Sort by due date (earliest first)
- `"due_date_desc"` - Sort by due date (latest first)

---

## Time Utilities Module

### `src/lib/time_utils.py`

```python
from datetime import datetime, timezone
from typing import Optional

def parse_date_input(date_str: str) -> Optional[datetime]:
    """Parse date input in YYYY-MM-DD format."""
    # Returns datetime at midnight local time

def parse_datetime_input(dt_str: str) -> Optional[datetime]:
    """Parse datetime input in YYYY-MM-DD HH:MM format."""
    # Returns datetime with time component

def is_overdue(due_date: Optional[datetime]) -> bool:
    """Check if due date is in the past."""

def is_due_today(due_date: Optional[datetime]) -> bool:
    """Check if due date is today."""

def calculate_next_due_date(
    current_due_date: datetime,
    pattern: RecurrencePattern
) -> datetime:
    """Calculate next due date based on recurrence pattern."""

def days_until(due_date: datetime) -> Optional[int]:
    """Return days until due date (negative if overdue)."""
```
