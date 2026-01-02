# Quickstart: Advanced Todo Features Implementation

**Feature**: 002-advanced-todo-features
**Created**: 2026-01-02

## Implementation Phases

### Phase 2.1: Foundation (Start Here)

1. **Add RecurrencePattern enum** (`src/models/enums.py`)
   ```python
   class RecurrencePattern(Enum):
       NONE = "None"
       DAILY = "Daily"
       WEEKLY = "Weekly"
       MONTHLY = "Monthly"
   ```

2. **Extend Task model** (`src/models/task.py`)
   - Add 6 new fields with defaults
   - Add derived properties (is_overdue, has_pending_reminder)
   - Update `to_dict()` to include new fields

3. **Create time utilities** (`src/lib/time_utils.py`)
   - `parse_date_input()` - YYYY-MM-DD
   - `parse_datetime_input()` - YYYY-MM-DD HH:MM
   - `is_overdue()` - past due date check
   - `is_due_today()` - today's due date check
   - `calculate_next_due_date()` - recurrence calculation

4. **Update validators** (`src/lib/validators.py`)
   - `validate_due_date()` - date format check
   - `validate_reminder()` - reminder-before-due check

### Phase 2.2: Service Layer

1. **Extend TodoService.add_task()**
   - Add parameters: due_date, reminder_time, is_recurring, recurrence_pattern
   - Validate recurrence pattern (if is_recurring=True, pattern != NONE)

2. **Add time management methods**
   - `set_task_due_date(task_id, due_date)`
   - `set_task_reminder(task_id, reminder_time)`
   - `acknowledge_reminder(task_id)`
   - `set_recurrence(task_id, is_recurring, pattern)`

3. **Implement recurring completion**
   - Modify `mark_complete()` to detect recurring tasks
   - Calculate next due date using `calculate_next_due_date()`
   - Create new Task instance with proper attributes
   - Return tuple (completed_task, new_instance_or_None)

4. **Add filter/sort capabilities**
   - `filter_by_due_date_status(status)` - overdue/today/upcoming/none
   - `sort_by_due_date(tasks, ascending)` - sort by due date
   - `get_tasks_with_pending_reminders()` - reminder check
   - `check_and_trigger_reminders()` - for CLI display

### Phase 2.3: CLI Integration

1. **Update menu** (`src/cli/menu.py`)
   - Add options 11-14: Set due date, Set reminder, Manage recurrence, Check reminders
   - Update add task submenu to include time options
   - Update update task submenu with time fields

2. **Add input functions** (`src/cli/input.py`)
   - `get_due_date_input()` - parse date/datetime
   - `get_reminder_input(due_date)` - relative or absolute
   - `get_recurrence_choice()` - daily/weekly/monthly/none

3. **Add output functions** (`src/cli/output.py`)
   - `format_due_date(task)` - format for display
   - `format_overdue_warning(task)` - overdue indicator
   - `format_reminder_status(task)` - reminder pending indicator
   - `format_recurrence_status(task)` - recurrence pattern
   - `display_pending_reminders(tasks)` - show all pending

4. **Update main handlers** (`src/cli/main.py`)
   - `handle_set_due_date()` - due date workflow
   - `handle_set_reminder()` - reminder workflow
   - `handle_manage_recurrence()` - recurrence workflow
   - `handle_check_reminders()` - reminder check workflow
   - Update `handle_add_task()` to include time options
   - Update `handle_update_task()` to include time fields
   - Update `handle_list_tasks()` to show time indicators

### Phase 2.4: Polish

1. **Run all existing tests** - verify backward compatibility
2. **Add new unit tests** for time utilities
3. **Add new unit tests** for service layer additions
4. **Add integration tests** for new workflows
5. **Edge case testing** - past dates, DST, month-end

## File Changes Summary

| File | Change Type | Description |
|------|-------------|-------------|
| `src/models/enums.py` | Create | RecurrencePattern enum |
| `src/models/task.py` | Modify | Add 6 new fields, derived properties |
| `src/lib/time_utils.py` | Create | Date parsing and calculation utilities |
| `src/lib/validators.py` | Modify | Add date/reminder validation |
| `src/services/todo_service.py` | Modify | Add time methods, recurring logic |
| `src/cli/menu.py` | Modify | Add 4 new menu options |
| `src/cli/input.py` | Modify | Add 3 new input functions |
| `src/cli/output.py` | Modify | Add 5 new output functions |
| `src/cli/main.py` | Modify | Add 4 handlers, update 2 handlers |
| `tests/unit/test_task_model.py` | Modify | Add tests for new fields |
| `tests/unit/test_todo_service.py` | Modify | Add tests for new methods |
| `tests/unit/test_time_utils.py` | Create | Tests for time utilities |
| `tests/integration/test_cli_integration.py` | Modify | Add new workflow tests |

## Key Algorithms

### Calculate Next Due Date (Monthly Edge Case)

```python
def calculate_next_due_date(current_due_date, pattern):
    if pattern == RecurrencePattern.DAILY:
        return current_due_date + timedelta(days=1)
    elif pattern == RecurrencePattern.WEEKLY:
        return current_due_date + timedelta(weeks=1)
    elif pattern == RecurrencePattern.MONTHLY:
        # Calculate next month
        year = current_due_date.year + (current_due_date.month == 12)
        month = (current_due_date.month % 12) + 1
        # Get last day of target month
        last_day = calendar.monthrange(year, month)[1]
        # Use min of current day and last day
        day = min(current_due_date.day, last_day)
        return current_due_date.replace(year=year, month=month, day=day)
```

### Check Pending Reminders

```python
def get_tasks_with_pending_reminders(self):
    pending = []
    now = datetime.now(timezone.utc)
    for task in self._tasks:
        if (task.reminder_time is not None and
            not task.reminder_acknowledged and
            now >= task.reminder_time):
            pending.append(task)
    return pending
```

### Recurring Completion Flow

```python
def mark_complete(self, task_id):
    task = self.get_task_by_id(task_id)

    # Mark current task complete
    task.mark_complete()

    # Handle recurrence
    new_instance = None
    if task.is_recurring:
        next_due = calculate_next_due_date(task.due_date, task.recurrence_pattern)
        new_instance = Task(
            id=self._next_id,
            title=task.title,
            description=task.description,
            priority=task.priority,
            tags=task.tags.copy(),
            status=Status.INCOMPLETE,
            due_date=next_due,
            is_recurring=True,
            recurrence_pattern=task.recurrence_pattern,
            original_task_id=task.id,
        )
        self._tasks.append(new_instance)
        self._next_id += 1

    return task, new_instance
```

## Validation Checklist

Before marking tasks complete:

- [ ] All new fields have defaults (backward compatibility)
- [ ] Monthly edge case handles Feb 28/29 correctly
- [ ] Reminder requires due date
- [ ] Reminder must be before due date
- [ ] Recurrence requires pattern (if is_recurring=True)
- [ ] Past due dates are accepted (marked overdue)
- [ ] No background workers used
- [ ] All Phase I tests still pass
- [ ] New tests cover all edge cases

## Common Errors to Handle

| Error | Message | User Action |
|-------|---------|-------------|
| Invalid date format | "Use YYYY-MM-DD or YYYY-MM-DD HH:MM" | Re-enter date |
| Reminder after due | "Reminder must be before due date" | Set earlier reminder or later due date |
| No due date for reminder | "Set a due date first" | Add due date |
| Recurrence without pattern | "Enable recurrence to set pattern" | Set pattern first |
| Task not found | "Task #N not found" | Verify task ID |

## Time Savings Targets (SC)

| Operation | Target | Verify With |
|-----------|--------|-------------|
| Set due date | < 5 sec | Manual timing |
| Configure reminder | < 10 sec | Manual timing |
| Recurring completion | < 2 sec | Automated test |
| Sort by due date | < 3 sec | Manual timing |
| All reminders trigger | 100% | Automated test |
| Overdue identification | 100% | Automated test |
