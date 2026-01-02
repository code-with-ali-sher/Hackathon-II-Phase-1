# Data Model: Advanced Todo Features

**Feature**: 002-advanced-todo-features
**Created**: 2026-01-02
**Base**: Extends Phase I Task model

## Entity: RecurrencePattern (Enum)

```python
class RecurrencePattern(Enum):
    """Recurrence frequency for tasks."""
    NONE = "None"           # Non-recurring (default)
    DAILY = "Daily"         # Every day
    WEEKLY = "Weekly"       # Every week (same weekday)
    MONTHLY = "Monthly"     # Same day each month
```

## Entity: Task (Extended)

### New Fields Added

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| `due_date` | `Optional[datetime]` | No | `None` | Task deadline (date + optional time) |
| `reminder_time` | `Optional[datetime]` | No | `None` | When to trigger reminder |
| `reminder_acknowledged` | `bool` | No | `False` | Has user dismissed reminder |
| `is_recurring` | `bool` | No | `False` | Is this a recurring task |
| `recurrence_pattern` | `RecurrencePattern` | No | `RecurrencePattern.NONE` | How often to repeat |
| `original_task_id` | `Optional[int]` | No | `None` | Reference to parent recurring task |

### Full Class Definition

```python
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import List, Optional

class Priority(Enum):
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"

class Status(Enum):
    COMPLETE = "Complete"
    INCOMPLETE = "Incomplete"

class RecurrencePattern(Enum):
    NONE = "None"
    DAILY = "Daily"
    WEEKLY = "Weekly"
    MONTHLY = "Monthly"

@dataclass
class Task:
    """Extended Task entity with time-based attributes."""
    id: int
    title: str
    description: str = ""
    priority: Priority = Priority.MEDIUM
    tags: List[str] = field(default_factory=list)
    status: Status = Status.INCOMPLETE
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    # Phase II additions
    due_date: Optional[datetime] = None           # Optional deadline
    reminder_time: Optional[datetime] = None      # Optional reminder trigger
    reminder_acknowledged: bool = False           # Reminder dismissed flag
    is_recurring: bool = False                    # Recurring task flag
    recurrence_pattern: RecurrencePattern = RecurrencePattern.NONE
    original_task_id: Optional[int] = None        # Parent task reference
```

### Field Validation Rules

1. **due_date**: Can be `None` or any future/past datetime
2. **reminder_time**: Must be `None` or before `due_date` (if due_date exists)
3. **reminder_acknowledged**: Ignored if `reminder_time` is `None`
4. **recurrence_pattern**: Only meaningful if `is_recurring` is `True`
5. **original_task_id**: Must reference existing task ID (optional, for recurring chain)

### Derived Properties (Computed)

```python
def is_overdue(self) -> bool:
    """Check if task is past due date."""
    if self.due_date is None:
        return False
    return datetime.now(timezone.utc) > self.due_date

def has_pending_reminder(self) -> bool:
    """Check if task has an unacknowledged reminder."""
    if self.reminder_time is None:
        return False
    if self.reminder_acknowledged:
        return False
    return datetime.now(timezone.utc) >= self.reminder_time

def is_recurring_instance(self) -> bool:
    """Check if this is a generated instance of a recurring task."""
    return self.original_task_id is not None
```

### Backward Compatibility

The extended Task model is fully backward compatible:
- All new fields have default values
- Existing code that creates Tasks without new fields works unchanged
- New fields are optional - tasks can exist without due dates/reminders

## Service Layer Changes

### TodoService (Extended)

#### New Methods

```python
def add_task(
    self,
    title: str,
    description: str = "",
    priority: Priority = Priority.MEDIUM,
    tags: Optional[List[str]] = None,
    due_date: Optional[datetime] = None,
    reminder_time: Optional[datetime] = None,
    is_recurring: bool = False,
    recurrence_pattern: RecurrencePattern = RecurrencePattern.NONE,
) -> Task:
    """Add task with optional time-based attributes."""

def update_task(
    self,
    task_id: int,
    due_date: Optional[datetime] = None,
    reminder_time: Optional[datetime] = None,
    is_recurring: bool = False,
    recurrence_pattern: RecurrencePattern = RecurrencePattern.NONE,
) -> Task:
    """Update task's time-based attributes."""

def mark_complete(self, task_id: int) -> Task:
    """Mark task complete. If recurring, creates next instance."""

def get_tasks_by_due_date(
    self,
    status: Optional[str] = None,  # "overdue", "today", "upcoming", "none"
) -> List[Task]:
    """Filter tasks by due date status."""

def get_tasks_with_pending_reminders(self) -> List[Task]:
    """Get all tasks with unacknowledged reminders that have triggered."""

def get_recurring_chain(self, original_task_id: int) -> List[Task]:
    """Get all instances of a recurring task."""
```

#### Method Modifications

- `filter_tasks()`: Add `due_date_status` parameter
- `sort_tasks()`: Add `sort_by="due_date"` option
- `get_display_tasks()`: Include overdue/pending reminder indicators

## Persistence Format

If persistence is added later, JSON representation:

```json
{
    "id": 1,
    "title": "Weekly report",
    "description": "",
    "priority": "Medium",
    "tags": ["work"],
    "status": "Incomplete",
    "created_at": "2026-01-01T10:00:00+00:00",
    "due_date": "2026-01-08T09:00:00+00:00",
    "reminder_time": "2026-01-08T08:00:00+00:00",
    "reminder_acknowledged": false,
    "is_recurring": true,
    "recurrence_pattern": "Weekly",
    "original_task_id": null
}
```

## Migration Strategy

Phase I to Phase II upgrade:

1. Load existing Task data (all fields present)
2. Add new columns with default values to all in-memory tasks
3. Service layer methods accept new parameters with defaults
4. Existing calls to `add_task(title)` work unchanged (new params use defaults)
5. Existing calls to `update_task()` work unchanged (new params are optional)
