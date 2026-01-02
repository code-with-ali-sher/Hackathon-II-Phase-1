# Quickstart: Basic CLI Todo (Phase I - Intermediate Level)

**Purpose**: Quick reference guide for running and testing the Phase I implementation
**Date**: 2026-01-02
**Reference**: [spec.md](spec.md), [plan.md](plan.md)

## Prerequisites

- Python 3.11 or higher installed
- No external dependencies required (uses standard library only)

## Running the Application

### From Project Root

```bash
python src/cli/main.py
```

The application will display the main menu:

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

### Expected User Flow

1. **Add Tasks**: Option 1 → Enter task details (title, optional description, priority, optional tags)
2. **View Tasks**: Option 2 → See list of all tasks or "No tasks found"
3. **Search Tasks**: Option 7 → Enter keyword to search across title, description, and tags
4. **Filter Tasks**: Option 8 → Filter by status, priority, or tag
5. **Sort Tasks**: Option 9 → Change display order (alphabetical, priority, creation order)
6. **Manage Tasks**: Use options 3-6 with task IDs
7. **Exit**: Option 10 → Application terminates

### Example Session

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

Enter your choice (1-10): 1
Enter task title: Buy groceries
Enter description (optional, press Enter to skip): Milk, eggs, bread
Enter priority (High/Medium/Low, default: Medium): High
Enter tags (comma-separated, optional): home, shopping
Task added successfully (ID: 1)

Enter your choice (1-10): 1
Enter task title: Write report
Enter description (optional, press Enter to skip): Q4 summary for boss
Enter priority (High/Medium/Low, default: Medium): Medium
Enter tags (comma-separated, optional): work, urgent
Task added successfully (ID: 2)

Enter your choice (1-10): 2

=== Task List ===

[1] [ ] High Buy groceries
    Description: Milk, eggs, bread
    Tags: home, shopping

[2] [ ] Medium Write report
    Description: Q4 summary for boss
    Tags: work, urgent

Enter your choice (1-10): 3
Enter task ID: 1
Task marked as complete

Enter your choice (1-10): 2

=== Task List ===

[1] [X] High Buy groceries
    Description: Milk, eggs, bread
    Tags: home, shopping

[2] [ ] Medium Write report
    Description: Q4 summary for boss
    Tags: work, urgent

Enter your choice (1-10): 7
Enter search keyword: work
Search results for 'work':

[2] [ ] Medium Write report
    Description: Q4 summary for boss
    Tags: work, urgent

Enter your choice (1-10): 8
=== Filter Tasks ===

1. By Status (Complete/Incomplete)
2. By Priority (High/Medium/Low)
3. By Tag
4. Clear Filter (show all)
5. Back to Main Menu

Enter choice (1-5): 2
=== Select Priority ===

1. High
2. Medium
3. Low

Enter choice (1-3): 1
Filter applied: High priority

Enter your choice (1-10): 2

=== Task List ===

[1] [X] High Buy groceries
    Description: Milk, eggs, bread
    Tags: home, shopping

1 tasks displayed

Enter your choice (1-10): 9
=== Sort Tasks ===

1. Alphabetical (by title)
2. Priority (High > Medium > Low)
3. Creation Order (default)
4. Back to Main Menu

Enter choice (1-4): 1
Sort order: Alphabetical

Enter your choice (1-10): 2

=== Task List ===

[1] [X] High Buy groceries
    Description: Milk, eggs, bread
    Tags: home, shopping

[2] [ ] Medium Write report
    Description: Q4 summary for boss
    Tags: work, urgent

Enter your choice (1-10): 10
Goodbye!
```

## Testing

### Run All Tests

```bash
pytest
```

### Run Specific Test Files

```bash
# Unit tests for Task model
pytest tests/unit/test_task_model.py

# Unit tests for TodoService
pytest tests/unit/test_todo_service.py

# Unit tests for validators
pytest tests/unit/test_validators.py

# Integration tests for CLI
pytest tests/integration/test_cli_integration.py
```

### Run Tests with Verbose Output

```bash
pytest -v
```

### Run Tests with Coverage

```bash
pytest --cov=src --cov-report=html
```

Coverage report will be generated in `htmlcov/index.html`.

## Development Workflow

### Project Structure

```
src/
├── models/
│   └── task.py              # Task data model, Priority/Status enums
├── services/
│   └── todo_service.py      # CRUD operations, search, filter, sort
├── cli/
│   ├── menu.py              # Menu display and navigation
│   ├── input.py             # Input validation and prompts
│   ├── output.py            # Formatted output display
│   └── main.py              # Entry point
└── lib/
    └── validators.py        # Validation utilities

tests/
├── unit/
│   ├── test_task_model.py
│   ├── test_todo_service.py
│   └── test_validators.py
├── integration/
│   └── test_cli_integration.py
└── conftest.py              # pytest fixtures
```

### Making Changes

1. Edit source files in `src/`
2. Run tests to verify: `pytest`
3. Run application manually: `python src/cli/main.py`
4. All changes should align with spec.md and plan.md

## Common Issues and Solutions

### Issue: ModuleNotFoundError

**Solution**: Ensure you're running from project root, not from inside `src/` directory.

```bash
# Correct
python src/cli/main.py

# Incorrect
cd src/cli
python main.py
```

### Issue: Python version too old

**Solution**: Upgrade to Python 3.11 or higher.

```bash
python --version  # Check version
```

### Issue: Tests not found

**Solution**: Install pytest:

```bash
pip install pytest
```

## Validation Checklist

After implementation, verify:

### Core Features

- [ ] Application runs without errors: `python src/cli/main.py`
- [ ] All menu options work (1-10)
- [ ] Can add tasks with valid titles
- [ ] Rejects empty/whitespace titles
- [ ] Rejects titles > 200 characters
- [ ] Can add tasks with optional description (0-500 chars)
- [ ] Priority defaults to Medium when not specified
- [ ] Validates priority input (High/Medium/Low only)
- [ ] Can add tasks with zero or more tags
- [ ] Tags parsed correctly from comma-separated input
- [ ] Can view task list (including empty list)

### Completion Tracking

- [ ] Can mark tasks complete/incomplete
- [ ] Status displayed correctly ([ ] vs [X])
- [ ] Error when marking non-existent task
- [ ] Error when marking already-complete task

### Update/Delete

- [ ] Can update task title
- [ ] Can update task description
- [ ] Can update task priority
- [ ] Can update task tags
- [ ] Can delete tasks
- [ ] Task IDs are NOT renumbered after deletion

### Search/Filter/Sort

- [ ] Search finds tasks by keyword in title
- [ ] Search finds tasks by keyword in description
- [ ] Search finds tasks by keyword in tags
- [ ] Search is case-insensitive
- [ ] Error shown when no search results
- [ ] Filter by status (complete/incomplete)
- [ ] Filter by priority (High/Medium/Low)
- [ ] Filter by tag (exact match, case-insensitive)
- [ ] Can clear filter
- [ ] Sort by alphabetical (A-Z)
- [ ] Sort by priority (High > Medium > Low)
- [ ] Sort by creation order (default)
- [ ] Sort resets on application restart

### User Experience

- [ ] Error messages are clear and actionable
- [ ] Confirmation messages appear for successful operations
- [ ] Task IDs are sequential and non-reusable
- [ ] Tasks display with all fields (status, priority, title, description, tags)
- [ ] Tasks without tags show "No tags"

## Success Criteria Verification

From spec.md success criteria:

- [ ] SC-001: Add task with priority/tags in <15 seconds
- [ ] SC-002: View list in <5 seconds (for 100 tasks)
- [ ] SC-003: Mark complete/incomplete in <10 seconds
- [ ] SC-004: Update task in <15 seconds
- [ ] SC-005: Delete task in <10 seconds
- [ ] SC-006: Search in <10 seconds
- [ ] SC-007: Filter in <5 seconds
- [ ] SC-008: Sort in <3 seconds
- [ ] SC-009: 100% of errors display clear messages
- [ ] SC-010: 100% of successes display confirmations
- [ ] SC-011: Complete full cycle (add, view, complete, update, search, delete) in <90 seconds
- [ ] SC-012: Search returns correct results with 100% accuracy
- [ ] SC-013: Filter returns correct results with 100% accuracy
- [ ] SC-014: Sort order displays correctly according to selected criterion

## Feature Reference

### Priority Levels

| Level | Description | Sort Order |
|-------|-------------|------------|
| High | High priority tasks | Displayed first when sorted by priority |
| Medium | Default priority | Displayed second when sorted by priority |
| Low | Low priority tasks | Displayed last when sorted by priority |

### Status Indicators

| Indicator | Meaning |
|-----------|---------|
| `[ ]` | Incomplete (default) |
| `[X]` | Complete |

### Tags

- Optional categorization labels
- Multiple tags per task (comma-separated)
- Displayed as comma-separated list
- Filtered by exact match (case-insensitive)

### Keyboard Shortcuts

- Ctrl+C: Graceful exit from anywhere
- Enter: Submit input
- Arrow keys: Not used (text input only)

## Next Steps After Phase I

Once Phase I is complete and validated:

1. Review implementation against tasks.md
2. All tests passing
3. Success criteria met
4. Ready to proceed to Phase II specification

Phase II will introduce:
- Persistent storage (file-based)
- More advanced features (to be defined)

See Phase II specification for details (to be created).
