"""
Output formatting functions for Phase I Todo application.

Provides consistent output formatting for all CLI operations.
"""
from datetime import datetime
from typing import List, Optional
from src.models.task import Task


def format_due_date(task: Task) -> str:
    """Format task's due date for display.

    Args:
        task: Task object

    Returns:
        Formatted due date string or empty string if no due date
    """
    if task.due_date is None:
        return ""

    due_str = task.due_date.strftime("%b %d, %Y")
    if task.due_date.hour != 0 or task.due_date.minute != 0:
        due_str += f" {task.due_date.strftime('%H:%M')}"
    return f"Due: {due_str}"


def format_overdue_warning(task: Task) -> str:
    """Generate overdue warning string.

    Args:
        task: Task object

    Returns:
        Overdue warning string or empty string if not overdue
    """
    if task.due_date is None or not task.is_overdue():
        return ""

    from datetime import datetime, timezone
    days_late = (datetime.now(timezone.utc) - task.due_date).days
    if days_late == 0:
        return "OVERDUE (today)"
    elif days_late == 1:
        return "OVERDUE (yesterday)"
    else:
        return f"OVERDUE ({days_late} days late)"


def format_reminder_status(task: Task) -> str:
    """Generate reminder status string.

    Args:
        task: Task object

    Returns:
        Reminder status string or empty string if no pending reminder
    """
    if task.reminder_time is None:
        return ""

    if task.reminder_acknowledged:
        return ""

    if task.has_pending_reminder():
        return "REMINDER PENDING"

    # Scheduled reminder
    reminder_str = task.reminder_time.strftime("%b %d %H:%M")
    return f"Reminder: {reminder_str}"


def display_pending_reminders(tasks: List[Task]) -> None:
    """Display all tasks with pending reminders.

    Args:
        tasks: List of Task objects with pending reminders
    """
    if not tasks:
        print("\nNo pending reminders.\n")
        return

    print("\n=== PENDING REMINDERS ===\n")
    for task in tasks:
        print(f"Task #{task.id}: {task.title}")
        if task.due_date:
            print(f"  Due: {task.due_date.strftime('%Y-%m-%d %H:%M')}")
        if task.reminder_time:
            print(f"  Reminder: {task.reminder_time.strftime('%Y-%m-%d %H:%M')}")
        print()
    print("Use option 6 to acknowledge a reminder.\n")


def format_recurrence_status(task: Task) -> str:
    """Generate recurrence status string.

    Args:
        task: Task object

    Returns:
        Recurrence status string or empty string if not recurring
    """
    if not task.is_recurring:
        return ""

    pattern_symbols = {
        "Daily": "Daily",
        "Weekly": "Weekly",
        "Monthly": "Monthly",
    }
    symbol = pattern_symbols.get(task.recurrence_pattern.value, "")
    return f"{symbol}"


def display_task(task: Task) -> None:
    """Display a single task with all fields.

    Args:
        task: Task object to display
    """
    # Status indicator
    status_indicator = "[X]" if task.is_complete() else "[ ]"

    # Priority indicator
    priority = task.priority.value

    # Tags
    tags_str = ", ".join(task.tags) if task.tags else "No tags"

    # Display format
    print(f"[{task.id}] {status_indicator} {priority} {task.title}")
    if task.description:
        print(f"    Description: {task.description}")
    print(f"    Tags: {tags_str}")

    # Due date
    due_str = format_due_date(task)
    if due_str:
        print(f"    {due_str}")

    # Overdue warning
    overdue_str = format_overdue_warning(task)
    if overdue_str:
        print(f"    {overdue_str}")

    # Recurrence status
    recur_str = format_recurrence_status(task)
    if recur_str:
        print(f"    {recur_str}")

    # Reminder status
    reminder_str = format_reminder_status(task)
    if reminder_str:
        print(f"    {reminder_str}")


def display_task_list(tasks: list) -> None:
    """Display a list of tasks.

    Args:
        tasks: List of Task objects to display
    """
    if not tasks:
        print("No tasks found")
        return

    for task in tasks:
        display_task(task)
        print()  # Empty line between tasks


def display_main_menu() -> None:
    """Display the main menu."""
    print("\n=== Todo List Application ===\n")
    print("1. Add Task")
    print("2. View Task List")
    print("3. Mark Task Complete")
    print("4. Mark Task Incomplete")
    print("5. Update Task")
    print("6. Delete Task")
    print("7. Search Tasks")
    print("8. Filter Tasks")
    print("9. Sort Tasks")
    print("10. Set Due Date")
    print("11. Set Reminder")
    print("12. Manage Recurrence")
    print("13. Check Reminders")
    print("14. Exit\n")
    print("Enter your choice (1-14): ", end="", flush=True)


def display_filter_menu() -> None:
    """Display the filter submenu."""
    print("\n=== Filter Tasks ===\n")
    print("1. By Status (Complete/Incomplete)")
    print("2. By Priority (High/Medium/Low)")
    print("3. By Tag")
    print("4. By Due Date Status")
    print("5. Clear Filter (show all)")
    print("6. Back to Main Menu\n")
    print("Enter choice (1-6): ", end="", flush=True)


def display_status_menu() -> None:
    """Display status filter options."""
    print("\n=== Select Status ===\n")
    print("1. Incomplete")
    print("2. Complete\n")
    print("Enter choice (1-2): ", end="", flush=True)


def display_priority_menu() -> None:
    """Display priority filter options."""
    print("\n=== Select Priority ===\n")
    print("1. High")
    print("2. Medium")
    print("3. Low\n")
    print("Enter choice (1-3): ", end="", flush=True)


def display_sort_menu() -> None:
    """Display the sort submenu."""
    print("\n=== Sort Tasks ===\n")
    print("1. Alphabetical (by title)")
    print("2. Priority (High > Medium > Low)")
    print("3. Creation Order (default)")
    print("4. Due Date")
    print("5. Back to Main Menu\n")
    print("Enter choice (1-5): ", end="", flush=True)


def display_search_prompt() -> None:
    """Display search prompt."""
    print("\nEnter search keyword: ", end="", flush=True)


def display_tag_prompt() -> None:
    """Display tag input prompt."""
    print("Enter tag to filter by: ", end="", flush=True)


def display_error(message: str) -> None:
    """Display an error message.

    Args:
        message: Error message to display
    """
    print(f"\nError: {message}\n")


def display_success(message: str) -> None:
    """Display a success message.

    Args:
        message: Success message to display
    """
    print(f"\n{message}\n")


def display_info(message: str) -> None:
    """Display an informational message.

    Args:
        message: Info message to display
    """
    print(f"\n{message}\n")


def display_tasks_count(count: int) -> None:
    """Display task count.

    Args:
        count: Number of tasks
    """
    print(f"\n{count} tasks displayed\n")


def display_search_results(keyword: str, count: int) -> None:
    """Display search results header.

    Args:
        keyword: Search keyword used
        count: Number of results found
    """
    print(f"\nSearch results for '{keyword}':\n")


def display_filter_applied(filter_type: str, value: str) -> None:
    """Display that a filter has been applied.

    Args:
        filter_type: Type of filter (status/priority/tag)
        value: Filter value
    """
    print(f"\nFilter applied: {value} {filter_type}\n")


def display_filter_cleared() -> None:
    """Display that filter has been cleared."""
    print("\nFilter cleared. Showing all tasks.\n")


def display_sort_applied(sort_by: str) -> None:
    """Display that sort order has been changed.

    Args:
        sort_by: Sort order applied
    """
    sort_names = {
        "alphabetical": "Alphabetical",
        "priority": "Priority",
        "creation": "Creation Order"
    }
    print(f"\nSort order: {sort_names.get(sort_by, sort_by)}\n")


def display_task_added(task_id: int) -> None:
    """Display task added confirmation.

    Args:
        task_id: ID of the newly added task
    """
    print(f"Task added successfully (ID: {task_id})")


def display_goodbye() -> None:
    """Display goodbye message."""
    print("\nGoodbye!\n")


def display_no_tasks() -> None:
    """Display no tasks message."""
    print("\nNo tasks found\n")
