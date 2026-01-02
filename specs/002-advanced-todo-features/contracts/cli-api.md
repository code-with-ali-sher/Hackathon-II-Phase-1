# CLI API Contracts

**Feature**: 002-advanced-todo-features
**Created**: 2026-01-02

## Menu Structure

Phase II adds new options to the existing 10-option menu.

### Updated Menu Options

```
1. List all tasks
2. Add new task
3. Update task
4. Delete task
5. Mark task complete
6. Mark task incomplete
7. Search tasks
8. Filter tasks
9. Sort tasks
10. Set due date
11. Set reminder      [NEW]
12. Manage recurrence [NEW]
13. Check reminders   [NEW]
14. Exit
```

### New CLI Handlers

#### `handle_set_due_date(service, task_id, due_date_input)`

Prompt for due date and set it on the task.

| Step | Action |
|------|--------|
| 1 | Get task_id from user |
| 2 | Get due_date input (format: YYYY-MM-DD or YYYY-MM-DD HH:MM) |
| 3 | Parse input using time_utils |
| 4 | Call `service.set_task_due_date(task_id, due_date)` |
| 5 | Display success message with new due date |

**Input Validation**:
- Empty input: Clear the due date (set to None)
- Invalid format: Show error and retry
- Past date: Accept (task becomes overdue but valid)

**Output**:
```
Task #3 due date set to: 2026-01-15 09:00
```

---

#### `handle_set_reminder(service, task_id, reminder_input)`

Prompt for reminder time and set it on the task.

| Step | Action |
|------|--------|
| 1 | Get task_id from user |
| 2 | Check if task has due date (required for reminder) |
| 3 | Get reminder offset or absolute time from user |
| 4 | Parse and validate (must be before due date) |
| 5 | Call `service.set_task_reminder(task_id, reminder_time)` |
| 6 | Display success message |

**Input Formats**:
- Relative: "30m" (30 minutes before), "2h" (2 hours before), "1d" (1 day before)
- Absolute: "2026-01-15 08:00"

**Validation**:
- Must have due date first
- Reminder must be before due date
- Can't set reminder if task is complete

**Output**:
```
Reminder set for 30 minutes before due date.
Task #3 reminder: 2026-01-15 08:30
```

---

#### `handle_manage_recurrence(service, task_id, pattern)`

Configure recurrence settings for a task.

| Step | Action |
|------|--------|
| 1 | Get task_id from user |
| 2 | Get recurrence choice: [D]aily, [W]eekly, [M]onthly, [N]one, [C]lear |
| 3 | Call `service.set_recurrence(task_id, is_recurring, pattern)` |
| 4 | Display success message |

**Output Examples**:
```
Task #5 is now set to recur weekly.
Recurrence cleared for Task #5.
```

---

#### `handle_check_reminders(service)`

Check for and display pending reminders.

| Step | Action |
|------|--------|
| 1 | Call `service.check_and_trigger_reminders()` |
| 2 | If any pending reminders: display them |
| 3 | Prompt to acknowledge each reminder |
| 4 | Call `service.acknowledge_reminder(task_id)` for acknowledged |
| 5 | Display confirmation |

**Output Format**:
```
=== PENDING REMINDERS ===

Task #3: Weekly report
  Due: 2026-01-15 09:00
  Reminder: 2026-01-15 08:30 (30 min before)
----------------------------------------------------
[A]cknowledge, [S]nooze 15min, [I]gnore: a

Reminder acknowledged for Task #3.
```

---

### Modified CLI Handlers

#### `handle_add_task(service)`

**New Steps**:

| Step | Action |
|------|--------|
| 1 | Get title (required) |
| 2 | Get description (optional) |
| 3 | Get priority (default Medium) |
| 4 | Get tags (optional) |
| 5 | Get due date (optional) - NEW |
| 6 | Get reminder (optional, only if due date set) - NEW |
| 7 | Get recurrence (optional) - NEW |
| 8 | Call `service.add_task(...)` with all parameters |
| 9 | Display created task |

---

#### `handle_update_task(service)`

**New Options** in update submenu:

```
Update Task #3 - Choose field to update:
1. Title
2. Description
3. Priority
4. Tags
5. Due date        [NEW]
6. Reminder        [NEW]
7. Recurrence      [NEW]
8. Cancel
```

---

#### `handle_list_tasks(service)`

**New Display Features**:

- Tasks with due dates show: `Due: YYYY-MM-DD [HH:MM]`
- Overdue tasks show: `⚠ OVERDUE: YYYY-MM-DD`
- Tasks with pending reminders show: `🔔 REMINDER PENDING`
- Recurring tasks show: `↻ Weekly` (pattern icon)

**New Sort Options**:

```
Sort by:
1. Creation date (default)
2. Alphabetical
3. Priority
4. Due date      [NEW]
5. Due date desc [NEW]
```

**New Filter Options**:

```
Filter by:
1. Status (complete/incomplete)
2. Priority
3. Tag
4. Due date status [NEW]
   - Overdue [NEW]
   - Due today [NEW]
   - Upcoming [NEW]
   - No due date [NEW]
5. Has pending reminder [NEW]
6. Is recurring [NEW]
```

---

### Input Functions (src/cli/input.py)

#### New Functions

```python
def get_due_date_input(prompt: str = "Due date") -> Optional[datetime]:
    """Get due date from user input.

    Accepts:
    - Empty: No due date (return None)
    - YYYY-MM-DD: Date only
    - YYYY-MM-DD HH:MM: Date with time

    Returns:
        Parsed datetime or None
    """

def get_reminder_input(due_date: Optional[datetime]) -> Optional[datetime]:
    """Get reminder time from user.

    Accepts:
    - Empty: No reminder
    - Nh: N hours before due
    - Nm: N minutes before due
    - Nd: N days before due
    - YYYY-MM-DD HH:MM: Absolute time

    Returns:
        Parsed datetime or None
    """

def get_recurrence_choice() -> RecurrencePattern:
    """Get recurrence pattern from user.

    Returns:
        RecurrencePattern.DAILY, WEEKLY, MONTHLY, or NONE
    """
```

### Output Functions (src/cli/output.py)

#### New Functions

```python
def format_due_date(task: Task) -> str:
    """Format task's due date for display.

    Returns:
        "Due: 2026-01-15" or "Due: 2026-01-15 09:00"
    """

def format_overdue_warning(task: Task) -> str:
    """Generate overdue warning string.

    Returns:
        "⚠ OVERDUE: Due 2026-01-10 (5 days late)"
    """

def format_reminder_status(task: Task) -> str:
    """Generate reminder status string.

    Returns:
        "🔔 REMINDER: 30 min before" or empty string
    """

def format_recurrence_status(task: Task) -> str:
    """Generate recurrence status string.

    Returns:
        "↻ Daily", "↻ Weekly", "↻ Monthly", or empty string
    """

def display_pending_reminders(tasks: List[Task]) -> None:
    """Display all tasks with pending reminders."""

def display_due_date_filter_options() -> None:
    """Display filter by due date status options."""
```

### Constants (src/cli/constants.py)

```python
# Date/time format constants
DATE_FORMAT = "%Y-%m-%d"
DATETIME_FORMAT = "%Y-%m-%d %H:%M"
DISPLAY_DATE_FORMAT = "%b %d, %Y"
DISPLAY_DATETIME_FORMAT = "%b %d, %Y %H:%M"

# Reminder input patterns
RELATIVE_TIME_PATTERN = re.compile(r'^(\d+)([mhd])$')

# Recurrence display symbols
RECURRENCE_SYMBOLS = {
    RecurrencePattern.DAILY: "↻ Daily",
    RecurrencePattern.WEEKLY: "↻ Weekly",
    RecurrencePattern.MONTHLY: "↻ Monthly",
}

# Status symbols
OVERDUE_SYMBOL = "⚠"
REMINDER_SYMBOL = "🔔"
```
