# Data Model: Basic CLI Todo (Phase I - Intermediate Level)

**Purpose**: Define the Task entity and its attributes for in-memory storage
**Date**: 2026-01-02
**Reference**: [spec.md](spec.md)

## Entity: Task

**Description**: Represents a single todo item in the in-memory task list. Contains all attributes required by the Phase I specification including priority levels, optional tags, and optional descriptions.

### Fields

| Field | Type | Constraints | Required | Default | Description |
|-------|------|-------------|----------|---------|-------------|
| `id` | `int` | Sequential, unique, non-reusable | Yes | Auto-generated | Auto-incremented integer starting from 1. Never reused after deletion. |
| `title` | `str` | 1-200 characters, not empty/whitespace-only | Yes | N/A | Task description/title. Supports UTF-8 characters including emojis and international text. |
| `description` | `str` | 0-500 characters, optional | No | `""` | Optional detailed description of the task. |
| `priority` | `enum` | "High", "Medium", or "Low" | Yes | `Medium` | Priority level for task organization and sorting. |
| `tags` | `List[str]` | 0+ items, each 1-50 characters | No | `[]` | Optional tags for task categorization. |
| `status` | `enum` | "Complete" or "Incomplete" | Yes | `Incomplete` | Current completion state of the task. |
| `created_at` | `datetime` | Auto-generated, immutable | Yes | Auto-generated | Timestamp when task was created. Used for ordering and display. |

### Field Validation Rules

#### `id`
- Generated automatically by the TodoService
- Starts at 1, increments by 1 for each new task
- Never reused after task deletion (FR-012)
- Immutable once assigned

#### `title`
- Must contain at least one non-whitespace character (FR-007)
- Maximum length of 200 characters (FR-008)
- UTF-8 encoded (supports Unicode)
- Can be modified via Update Task operation (FR-005)

#### `description`
- Optional field (FR-002)
- Maximum length of 500 characters
- Empty string (`""`) stored when not provided
- Can be modified via Update Task operation (FR-005)
- Displayed in task list, may be truncated if very long

#### `priority`
- Three valid values: `High`, `Medium`, `Low` (FR-015)
- Case-insensitive input (FR-017)
- Default value when task created: `Medium` (FR-016)
- Can be modified via Update Task operation (FR-019)
- Used for sorting (High > Medium > Low) (FR-040)

#### `tags`
- Optional field (FR-020)
- Zero or more tags per task
- Each tag: 1-50 characters (FR-021)
- Free-form strings (alphanumeric, spaces, punctuation)
- Input: comma-separated string converted to list (FR-025)
- Display: comma-separated list
- Can be modified via Update Task operation (FR-024)
- Empty tags display as "No tags"

#### `status`
- Two valid states: `Complete` and `Incomplete` (FR-013)
- Default value when task created: `Incomplete`
- Can be toggled via Mark Complete/Incomplete operations (FR-004)
- Does not affect other task attributes

#### `created_at`
- Automatically set to current UTC datetime when task is created
- Immutable once set
- Used for ordering (tasks displayed in creation order by default) (FR-041)

### State Transitions

```
Created → "Incomplete" (default)
"Incomplete" → "Complete" (Mark Complete operation)
"Complete" → "Incomplete" (Mark Incomplete operation)
```

Status transitions do not affect the `id`, `title`, `description`, `priority`, `tags`, or `created_at` fields.

### Relationships

No external relationships in Phase I. Tasks exist as independent entities in the in-memory list.

### Storage Representation

In Phase I, tasks are stored in memory as a Python list of Task objects:

```python
# src/models/task.py
from enum import Enum
from datetime import datetime
from typing import List

class Priority(Enum):
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"

class Status(Enum):
    INCOMPLETE = "Incomplete"
    COMPLETE = "Complete"

class Task:
    def __init__(
        self,
        id: int,
        title: str,
        priority: Priority = Priority.MEDIUM,
        description: str = "",
        tags: List[str] = None,
        status: Status = Status.INCOMPLETE,
        created_at: datetime = None
    ):
        self.id = id
        self.title = title
        self.priority = priority
        self.description = description
        self.tags = tags if tags is not None else []
        self.status = status
        self.created_at = created_at or datetime.now()
```

**Storage Example**:
```python
[
    Task(
        id=1,
        title="Buy groceries",
        priority=Priority.HIGH,
        description="Milk, eggs, bread",
        tags=["home", "shopping"],
        status=Status.INCOMPLETE,
        created_at=datetime(2025, 12, 31, 14, 30, 0)
    ),
    Task(
        id=2,
        title="Write report",
        priority=Priority.MEDIUM,
        description="Q4 summary for boss",
        tags=["work", "urgent"],
        status=Status.COMPLETE,
        created_at=datetime(2025, 12, 31, 15, 45, 0)
    )
]
```

**Storage Constraints**:
- Data exists only in application memory
- Lost when application terminates (FR-046)
- No persistence to files or databases (FR-045)
- Maximum capacity limited by available system memory

### Data Access Patterns

**Create Task**:
1. Assign next available ID from `_next_id` counter
2. Increment `_next_id` counter
3. Create Task object with provided values and defaults
4. Append to `_tasks` list

**Read Tasks**:
- Get all tasks: return `_tasks` list
- Get by ID: iterate and match `task.id == target_id`
- Search: filter by keyword in title/description/tags
- Filter: filter by status/priority/tag criteria
- Sort: sort by title/priority/creation order (display-time only)

**Update Task**:
1. Find task by ID
2. Update only specified fields (title, description, priority, tags)
3. Preserve id, status, and created_at

**Delete Task**:
1. Find task by ID
2. Remove from `_tasks` list
3. ID is NOT reused (FR-012)

### Validation Utilities

**Title Validation**:
```python
def validate_title(title: str) -> tuple[bool, str]:
    if not title or not title.strip():
        return False, "Task title cannot be empty"
    if len(title) > 200:
        return False, "Task title must be 200 characters or less"
    return True, ""
```

**Priority Validation**:
```python
def validate_priority(priority_str: str) -> tuple[bool, Priority, str]:
    priority_map = {"high": Priority.HIGH, "medium": Priority.MEDIUM, "low": Priority.LOW}
    normalized = priority_str.strip().lower()
    if normalized in priority_map:
        return True, priority_map[normalized], ""
    return False, None, "Invalid priority. Valid options: High, Medium, Low"
```

**Tags Parsing**:
```python
def parse_tags(tags_input: str) -> List[str]:
    if not tags_input.strip():
        return []
    return [tag.strip() for tag in tags_input.split(",") if tag.strip()]
```

### Future Considerations (Out of Scope for Phase I)

These concepts are intentionally excluded from Phase I:

- Persistent storage (files, databases)
- Multiple task lists or workspaces
- Multi-user support
- Authentication or authorization
- Task due dates or deadlines
- Task dependencies or subtasks
- Recurring task logic
- Export/import functionality

These will be considered in later phases if specified.
