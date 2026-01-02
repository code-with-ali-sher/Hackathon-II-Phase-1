# Implementation Plan: Basic CLI Todo (Phase I - Intermediate Level)

**Branch**: `001-basic-cli-todo` | **Date**: 2026-01-02 | **Spec**: [spec.md](spec.md)
**Input**: Phase I specification with Core Task Management, Priorities, Tags, Search, Filter, and Sort features

## Summary

This plan defines the technical approach for implementing Phase I of the Evolution of Todo project - a Python console application for single-user task management with in-memory persistence. The application provides a menu-driven CLI for CRUD operations on tasks, with additional capabilities for task prioritization, tagging, searching, filtering, and sorting. All data exists only in runtime memory and is lost when the application terminates.

## Technical Context

**Language/Version**: Python 3.11+ (standard library only, no external dependencies)
**Primary Dependencies**: None (uses Python standard library: `datetime`, `enum`, `typing`, `sys`)
**Storage**: In-memory only (Python list/dict structure, no persistence)
**Testing**: pytest (standard library `unittest` as fallback)
**Target Platform**: Any system with Python 3.11+ (Windows, macOS, Linux)
**Project Type**: Single console application
**Performance Goals**: Sub-second response for all operations (SC-001 through SC-008)
**Constraints**: No external services, no file I/O, no database, single-user, single-threaded
**Scale/Scope**: Up to hundreds of tasks (in-memory, performance not a concern for Phase I)

## Constitution Check

*GATE: Must pass before proceeding with implementation design.*

| Principle | Status | Notes |
|-----------|--------|-------|
| Spec-Driven Development (Mandatory) | ✅ PASS | Spec.md exists with all required sections |
| Agent Behavior Rules | ✅ PASS | Plan defines HOW only, no code implementation |
| Phase Governance | ✅ PASS | Scope matches Phase I spec exactly, no future-phase leakage |
| Technology Stack Requirements | ✅ PASS | Python standard library only, no FastAPI/SQLModel (in-memory, no persistence needed) |
| Quality Principles | ✅ PASS | Simple architecture, clear separation of concerns |

**Technology Stack Justification**: Phase I explicitly requires in-memory execution with no external services or persistence. Therefore:
- No FastAPI (no web/API layer in Phase I)
- No SQLModel (no database in Phase I)
- No external dependencies (standard library only)
- This is a design constraint from the specification, not an omission

## Project Structure

### Documentation (this feature)

```text
specs/001-basic-cli-todo/
├── plan.md              # This file (/sp.plan command output)
├── spec.md              # Feature requirements (/sp.specify command output)
├── research.md          # N/A - no clarifications needed for Phase I
├── data-model.md        # Task entity definition (updated for Phase I)
├── quickstart.md        # Usage guide (updated for Phase I)
├── contracts/           # N/A - no API contracts for CLI app
└── tasks.md             # Implementation tasks (/sp.tasks command output)
```

### Source Code (repository root)

```text
# Single project structure (Option 1)
src/
├── models/
│   └── task.py          # Task data class and Priority/Status enums
├── services/
│   └── todo_service.py  # Business logic: CRUD, search, filter, sort
├── cli/
│   ├── menu.py          # Menu display and navigation
│   ├── input.py         # Input validation and prompts
│   ├── output.py        # Formatted output display
│   └── main.py          # Entry point and main loop
└── lib/
    └── validators.py    # Validation utilities (title, priority, tags)

tests/
├── unit/
│   ├── test_task_model.py
│   ├── test_todo_service.py
│   └── test_validators.py
├── integration/
│   └── test_cli_integration.py
└── conftest.py          # pytest fixtures
```

**Structure Decision**: Single project with three layers:
1. **models/** - Data structures (Task, Priority enum, Status enum)
2. **services/** - Business logic layer (task storage, operations, search/filter/sort)
3. **cli/** - Presentation layer (menus, input, output)

This separation ensures:
- Testability: Services can be unit tested independently
- Maintainability: Changes to one layer don't affect others
- Clarity: Clear boundaries between data, logic, and presentation

---

## Technical Design

### 1. Overall Application Structure

The application follows a simple layered architecture:

```
┌─────────────────────────────────────┐
│           cli/main.py               │  (Entry point, main loop)
├─────────────────────────────────────┤
│           cli/menu.py               │  (Menu display, navigation)
├─────────────────────────────────────┤
│  cli/input.py  │  cli/output.py     │  (User interaction layer)
├─────────────────────────────────────┤
│         todo_service.py             │  (Business logic layer)
├─────────────────────────────────────┤
│           task.py                   │  (Data model layer)
└─────────────────────────────────────┘
```

**Single Entry Point**: `src/cli/main.py` contains the `main()` function that:
1. Initializes the TodoService instance (creates in-memory storage)
2. Enters the main menu loop
3. Routes user input to appropriate handlers
4. Exits cleanly when user selects option

**Logical Separation**:
- **Data Management**: Task class and TodoService manage task data
- **Business Rules**: TodoService encapsulates all operations (add, update, delete, search, filter, sort)
- **CLI Interaction**: menu.py, input.py, output.py handle all user-facing concerns

### 2. Task Data Model Implementation Strategy

#### Task Class Structure

```python
# src/models/task.py

from enum import Enum
from datetime import datetime
from typing import List, Optional

class Priority(Enum):
    """Task priority levels as specified in Phase I."""
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"

class Status(Enum):
    """Task completion status."""
    INCOMPLETE = "Incomplete"
    COMPLETE = "Complete"

class Task:
    """Represents a single todo item in memory."""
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

**Field Handling**:
- **id**: Assigned sequentially by TodoService, never modified after creation
- **title**: Required, validated 1-200 characters
- **description**: Optional, stored as empty string if not provided
- **priority**: Enum with three values, defaults to MEDIUM
- **tags**: List of strings, empty list if not provided
- **status**: Enum toggled between COMPLETE/INCOMPLETE
- **created_at**: Auto-set to current datetime, immutable

#### Priority Handling

Priority is implemented as an Enum class to:
- Ensure only valid values (High, Medium, Low)
- Enable case-insensitive comparison (user input normalized)
- Support priority ordering (High > Medium > Low for sorting)

#### Tags Handling

Tags are stored as a Python list of strings:
- Each tag is 1-50 characters
- Tags are optional (empty list allowed)
- Multiple tags per task supported
- Input: comma-separated string converted to list
- Output: comma-separated string for display

### 3. Task Storage and Identification

#### In-Memory Collection Strategy

The TodoService maintains tasks in a simple Python list:

```python
# src/services/todo_service.py

class TodoService:
    def __init__(self):
        self._tasks: List[Task] = []
        self._next_id: int = 1
        self._current_sort: SortOption = SortOption.CREATION_ORDER
        self._current_filter: Optional[FilterCriteria] = None
```

**Storage Characteristics**:
- Tasks stored in `_tasks` list (creation order preserved)
- `_next_id` counter for sequential ID generation
- `_current_sort` tracks display sort order
- `_current_filter` tracks active filter (None = show all)

#### Unique Task ID Generation and Management

**ID Assignment**:
1. `_next_id` starts at 1
2. When adding a task: `task_id = self._next_id; self._next_id += 1`
3. ID is assigned once and never changes

**ID Non-Reuse**:
- Deleted task IDs are never reused (FR-012)
- `_next_id` continues incrementing regardless of deletions
- Result: Gaps in ID sequence after deletions (this is expected behavior)

#### Task Lookup, Update, and Deletion

**Lookup by ID**:
```python
def get_task(self, task_id: int) -> Optional[Task]:
    """Find task by ID. Returns None if not found."""
    for task in self._tasks:
        if task.id == task_id:
            return task
    return None
```

**Update Operation**:
1. Validate task_id exists
2. Update only specified fields (title, description, priority, tags)
3. Preserve id, status, and created_at

**Delete Operation**:
1. Validate task_id exists
2. Remove task from `_tasks` list by value
3. No ID renumbering (FR-012)

### 4. CLI Control Flow

#### Main Menu Structure

```
=== Todo List Application ===

1. Add Task
2. View Task List
3. Mark Task Complete
4. Mark Task Incomplete
5. Update Task
6. Delete Task
7. Search Tasks
8. Filter Tasks
9. Sort Tasks
10. Exit

Enter your choice (1-10):
```

#### User Navigation

1. User sees main menu
2. Enters numeric choice (1-10)
3. Invalid input prompts re-entry with error message
4. Valid choice invokes corresponding handler
5. Handler returns to main menu after completion
6. User can exit at any time with Ctrl+C (graceful termination)

#### Input Prompts

Each feature has specific prompts:

**Add Task**:
```
Enter task title: [user input - required]
Enter description (optional, press Enter to skip): [user input - optional]
Enter priority (High/Medium/Low, default: Medium): [user input - optional]
Enter tags (comma-separated, optional): [user input - optional]
```

**Update Task**:
```
Enter task ID: [numeric input]
What to update?
1. Title
2. Description
3. Priority
4. Tags
5. All fields

Enter choice (1-5): [numeric input]
```

#### Looping and Exit Strategy

```python
# src/cli/main.py

def main():
    service = TodoService()
    while True:
        menu.display_main()
        choice = input.get_menu_choice(1, 10)
        if choice == 10:  # Exit
            break
        handler = MENU_HANDLERS[choice]
        handler(service)
    print("Goodbye!")
```

**Exit Behavior**:
- User selects "Exit" (option 10)
- Application prints "Goodbye!"
- Loop terminates
- Python process exits
- All in-memory data is lost (as specified)

### 5. Feature Execution Flow

#### Add Task Flow

```
1. Display "Enter task title:"
2. Get user input
3. Validate: 1-200 chars, not empty/whitespace
   - If invalid: show error, repeat prompt
4. Display "Enter description (optional):"
5. Get user input (may be empty)
6. Display "Enter priority (High/Medium/Low, default: Medium):"
7. Get user input
8. Normalize to enum (case-insensitive)
   - If invalid: show error, repeat prompt
9. Display "Enter tags (comma-separated, optional):"
10. Get user input
11. Parse comma-separated tags
12. Create Task with all inputs
13. Store in TodoService
14. Display "Task added successfully (ID: N)"
15. Return to main menu
```

#### View Task List Flow

```
1. Check if any tasks exist
   - If empty: display "No tasks found", return to menu
2. Apply current filter (if any)
3. Sort filtered tasks by current sort option
4. Display header: "=== Task List ==="
5. For each task, display:
   - [ID] [Status indicator] [Priority] Title
   - Description (if present, possibly truncated)
   - Tags: tag1, tag2, tag3 (or "No tags")
6. Display footer: "X tasks displayed"
7. Return to main menu
```

**Status Indicator**: `[ ]` for incomplete, `[X]` for complete
**Priority Display**: Shows priority level (High/Medium/Low)

#### Update Task Flow

```
1. Display "Enter task ID:"
2. Get numeric input
3. Validate ID exists
   - If invalid: show "Task not found", return to menu
4. Display "What to update? 1. Title 2. Description 3. Priority 4. Tags 5. All"
5. Get menu choice
6. Based on choice:
   - Title: Prompt, validate 1-200 chars
   - Description: Prompt (optional)
   - Priority: Prompt, validate High/Medium/Low
   - Tags: Prompt, parse comma-separated
   - All: Prompt for all fields
7. Update task with new values
8. Display "Task updated successfully"
9. Return to main menu
```

#### Delete Task Flow

```
1. Display "Enter task ID:"
2. Get numeric input
3. Validate ID exists
   - If invalid: show "Task not found", return to menu
4. Optional: Display "Are you sure? (y/n)" confirmation
5. Remove task from list
6. Display "Task deleted successfully"
7. Return to main menu
```

**ID Persistence**: Deleted task IDs are NOT reused (FR-012)

#### Mark Task Complete/Incomplete Flow

**Mark Complete**:
```
1. Display "Enter task ID:"
2. Get numeric input
3. Validate ID exists
   - If invalid: show "Task not found", return to menu
4. Check task is not already complete
   - If already complete: show "Task already complete"
5. Set task.status = Status.COMPLETE
6. Display "Task marked as complete"
7. Return to main menu
```

**Mark Incomplete**:
```
1. Display "Enter task ID:"
2. Get numeric input
3. Validate ID exists
   - If invalid: show "Task not found", return to menu
4. Check task is not already incomplete
   - If already incomplete: show "Task already incomplete"
5. Set task.status = Status.INCOMPLETE
6. Display "Task marked as incomplete"
7. Return to main menu
```

### 6. Search, Filter, and Sort Strategy

#### Keyword Search Flow

```
1. Display "Enter search keyword:"
2. Get user input
3. Validate: not empty/whitespace-only
   - If invalid: show error, repeat prompt
4. Convert keyword to lowercase (case-insensitive search)
5. Filter tasks where:
   - keyword in task.title (lowercase)
   - OR keyword in task.description (lowercase)
   - OR keyword in any of task.tags (lowercase)
6. Sort results by current sort option
7. Display matching tasks (same format as View Task List)
8. If no matches: "No tasks found matching '[keyword]'"
9. Return to main menu
```

**Search Implementation**:
```python
def search_tasks(self, keyword: str) -> List[Task]:
    keyword_lower = keyword.lower()
    return [
        task for task in self._tasks
        if (keyword_lower in task.title.lower() or
            keyword_lower in task.description.lower() or
            any(keyword_lower in tag.lower() for tag in task.tags))
    ]
```

#### Single-Filter Application Logic

**Filter Menu**:
```
=== Filter Tasks ===

1. By Status (Complete/Incomplete)
2. By Priority (High/Medium/Low)
3. By Tag
4. Clear Filter (show all)
5. Back to Main Menu

Enter choice (1-5):
```

**Filter Logic**:

1. **By Status**:
   ```
   Display "1. Incomplete  2. Complete"
   Get user choice
   Filter tasks where task.status matches selected status
   Set _current_filter to FilterCriteria(type='status', value=status)
   ```

2. **By Priority**:
   ```
   Display "1. High  2. Medium  3. Low"
   Get user choice
   Filter tasks where task.priority matches selected priority
   Set _current_filter to FilterCriteria(type='priority', value=priority)
   ```

3. **By Tag**:
   ```
   Display "Enter tag name:"
   Get user input
   Convert to lowercase (case-insensitive)
   Filter tasks where tag in task.tags
   Set _current_filter to FilterCriteria(type='tag', value=tag)
   ```

4. **Clear Filter**:
   ```
   Set _current_filter = None
   Display "Filter cleared - showing all tasks"
   ```

**Filter Behavior**:
- Only single-filter operations (FR-035)
- Filter is stored and applied to View Task List
- View Task List displays filtered results

#### Sorting Logic (Display-Time Only)

**Sort Menu**:
```
=== Sort Tasks ===

1. Alphabetical (by title)
2. Priority (High > Medium > Low)
3. Creation Order (default)
4. Back to Main Menu

Enter choice (1-4):
```

**Sort Implementation**:

1. **Alphabetical**: Sort by `task.title` (case-insensitive A-Z)
2. **Priority**: Sort by priority value (High first, then Medium, then Low)
   - Within same priority: sort by creation order (stable sort)
3. **Creation Order**: Original order (oldest first) - default

**Display-Time Application**:
```python
def get_display_tasks(self) -> List[Task]:
    """Return tasks in current display order, optionally filtered."""
    tasks = self._tasks
    # Apply filter
    if self._current_filter:
        tasks = self._apply_filter(tasks, self._current_filter)
    # Apply sort
    return self._sort_tasks(tasks, self._current_sort)
```

**Key Design Decision**: Sorting is applied at display time, not stored. The `_tasks` list maintains creation order; `_sort_tasks()` creates a new sorted list for display.

**Persistence**: Sort order resets when application restarts (FR-044)

### 7. Error Handling and Validation Strategy

#### Invalid Input Handling

**Non-numeric Task ID**:
```
Enter task ID: abc
Error: Please enter a valid number
Enter task ID: [re-prompt]
```

**Empty/Whitespace Input**:
```
Enter task title:
Error: Task title cannot be empty
Enter task title: [re-prompt]
```

**Input Too Long**:
```
Enter task title: [201+ characters]
Error: Task title must be 200 characters or less
Enter task title: [re-prompt]
```

**Invalid Priority**:
```
Enter priority (High/Medium/Low): Urgent
Error: Invalid priority. Valid options: High, Medium, Low
Enter priority: [re-prompt]
```

#### Invalid Task ID Handling

**Non-existent ID**:
```
Enter task ID: 999
Error: Task not found (ID 999 does not exist)
```

**Deleted ID**:
```
Enter task ID: 5
Error: Task not found (ID 5 was deleted)
```

#### Empty Results (Search/Filter)

**No Search Matches**:
```
Enter keyword: xyz
No tasks found matching 'xyz'
```

**No Filter Matches**:
```
[After filtering by priority=High when no high-priority tasks exist]
No tasks found matching filter
```

**Empty Task List**:
```
[View Task List with no tasks]
No tasks found
```

#### Graceful CLI Feedback Messages

**Error Messages**: Clear, actionable, prefixed with "Error:"
- "Error: Task title cannot be empty"
- "Error: Invalid priority. Valid options: High, Medium, Low"
- "Error: Task not found (ID 5)"

**Success Messages**: Confirm action completed, include task ID
- "Task added successfully (ID: 1)"
- "Task marked as complete"
- "Task deleted successfully"
- "Filter cleared - showing all tasks"

### 8. Output Formatting

#### Consistent Task Display Format

**Standard Task Display**:
```
=== Task List ===

[1] [ ] High Buy groceries
    Description: Milk, eggs, bread
    Tags: home, shopping

[2] [X] Medium Write report
    Description: Q4 summary for boss
    Tags: work, urgent

[3] [ ] Low Read book
    No description
    Tags: personal, hobby
```

**Display Elements**:
- **ID**: `[1]` in brackets
- **Status**: `[ ]` incomplete, `[X]` complete
- **Priority**: Displayed after status (High/Medium/Low)
- **Title**: Task title
- **Description**: Indented, only if present
- **Tags**: "Tags: tag1, tag2, tag3" or "No tags" if empty

**Compact Format Option** (for very long lists):
```
=== Task List (3 tasks) ===

[1] [ ] High: Buy groceries (home, shopping)
[2] [X] Medium: Write report (work, urgent)
[3] [ ] Low: Read book (personal, hobby)
```

#### Clear Indication of Status, Priority, Tags

**Status**:
- `[ ]` = Incomplete
- `[X]` = Complete

**Priority**:
- `High` = High priority (displayed first when sorted by priority)
- `Medium` = Medium priority (default)
- `Low` = Low priority (displayed last when sorted by priority)

**Tags**:
- Displayed as comma-separated list after "Tags:"
- Empty tags: "No tags"
- Multiple tags: "work, home, urgent"
- Case preserved in storage, displayed as entered

---

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| Three-layer architecture | Clear separation of concerns for testability | Single-file approach would mix CLI, logic, and data - hard to test |
| Enum classes for Priority/Status | Type safety, validation, case-insensitive comparison | String constants would allow invalid values |
| Separate validators module | Reusable validation logic across add/update | Inline validation would duplicate code |

---

## Key Design Decisions

| Decision | Rationale | Alternatives Considered |
|----------|-----------|------------------------|
| Python list for storage | Simple, in-memory, matches Phase I constraints | Dictionary (more complex, no benefit for sequential IDs) |
| Sequential integer IDs | Simple, user-friendly, matches spec | UUIDs (overkill, less user-friendly) |
| Display-time sorting | Original order preserved, flexible | Store sorted order (would complicate update/delete) |
| Case-insensitive search/filter | Better user experience | Case-sensitive (less intuitive) |
| No pagination | Phase I scope, small task lists expected | Pagination (Phase II+ feature) |

---

## Success Criteria Validation

| Criterion | How Validated |
|-----------|---------------|
| SC-001: Add task <15s | Manual timing during testing |
| SC-002: View list <5s (100 tasks) | Performance test with 100 tasks |
| SC-003: Mark complete/incomplete <10s | Manual timing during testing |
| SC-004: Update task <15s | Manual timing during testing |
| SC-005: Delete task <10s | Manual timing during testing |
| SC-006: Search <10s | Manual timing during testing |
| SC-007: Filter <5s | Manual timing during testing |
| SC-008: Sort <3s | Manual timing during testing |
| SC-009: 100% errors clear | Test all error paths |
| SC-010: 100% successes confirm | Test all success paths |
| SC-011: Full cycle <90s | End-to-end manual test |
| SC-012: Search 100% accuracy | Test all search scenarios |
| SC-013: Filter 100% accuracy | Test all filter scenarios |
| SC-014: Sort order correct | Test all sort options |

---

## Notes

**Architecture Alignment**:
- Simple layered architecture (models → services → cli)
- No over-engineering for Phase I scope
- Clear separation enables future phases

**Phase I Boundaries**:
- No persistence (data lost on exit)
- No authentication (single user)
- No external services (standard library only)
- No future-phase features (search/filter/sort only as specified)

**Implementation Readiness**:
- Plan provides sufficient detail for task generation
- All design decisions traceable to specification
- No unresolved technical questions
