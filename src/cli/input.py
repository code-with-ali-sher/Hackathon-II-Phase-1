"""
Input handling functions for Phase I Todo application.

Provides validated input functions for all CLI operations.
"""
from datetime import datetime
from typing import Optional
from src.models.task import Priority, Status
from src.models.enums import RecurrencePattern
from src.lib.validators import validate_title, validate_priority, parse_tags, validate_due_date, validate_reminder


def get_menu_choice(min_val: int, max_val: int) -> int:
    """Get and validate a menu choice from user input.

    Args:
        min_val: Minimum valid choice value
        max_val: Maximum valid choice value

    Returns:
        Validated choice integer

    Loops until valid input is received.
    """
    while True:
        try:
            choice = int(input().strip())
            if min_val <= choice <= max_val:
                return choice
            else:
                print(f"Please enter a number between {min_val} and {max_val}: ", end="", flush=True)
        except ValueError:
            print(f"Please enter a valid number ({min_val}-{max_val}): ", end="", flush=True)


def get_task_id() -> int:
    """Get and validate a task ID from user input.

    Returns:
        Validated task ID integer (positive)
    """
    while True:
        try:
            task_id = int(input().strip())
            if task_id > 0:
                return task_id
            else:
                print("Task ID must be a positive number: ", end="", flush=True)
        except ValueError:
            print("Please enter a valid task ID: ", end="", flush=True)


def get_task_title() -> str:
    """Get and validate a task title from user input.

    Returns:
        Validated task title string

    Raises:
        ValueError: If title is empty or too long
    """
    while True:
        title = input().strip()
        is_valid, error = validate_title(title)
        if is_valid:
            return title
        else:
            print(f"{error}. Please try again: ", end="", flush=True)


def get_task_description() -> str:
    """Get an optional task description from user input.

    Returns:
        Task description string (may be empty)
    """
    desc = input().strip()
    return desc


def get_priority_input() -> Priority:
    """Get and validate priority input from user.

    Returns:
        Priority enum value (defaults to MEDIUM if empty)
    """
    while True:
        priority_str = input().strip()
        is_valid, priority, error = validate_priority(priority_str)
        if is_valid:
            return priority
        else:
            print(f"{error} Please try again: ", end="", flush=True)


def get_tags_input() -> list:
    """Get and parse tags input from user.

    Returns:
        List of tag strings (empty list if input is empty)
    """
    tags_input = input().strip()
    return parse_tags(tags_input)


def get_search_keyword() -> str:
    """Get search keyword from user input.

    Returns:
        Search keyword string (must not be empty or whitespace only)
    """
    while True:
        keyword = input().strip()
        if keyword:
            return keyword
        else:
            print("Search keyword cannot be empty. Please try again: ", end="", flush=True)


def get_filter_type() -> str:
    """Get filter type choice from user.

    Returns:
        Filter type string: "status", "priority", or "tag"
    """
    while True:
        choice = input().strip()
        if choice in ["1", "2", "3"]:
            if choice == "1":
                return "status"
            elif choice == "2":
                return "priority"
            else:
                return "tag"
        else:
            print("Please enter 1, 2, or 3: ", end="", flush=True)


def get_status_choice() -> Status:
    """Get status choice from user for filtering.

    Returns:
        Status enum value
    """
    while True:
        choice = input().strip()
        if choice == "1":
            return Status.INCOMPLETE
        elif choice == "2":
            return Status.COMPLETE
        else:
            print("Please enter 1 or 2: ", end="", flush=True)


def get_priority_choice() -> Priority:
    """Get priority choice from user for filtering.

    Returns:
        Priority enum value
    """
    while True:
        choice = input().strip()
        if choice == "1":
            return Priority.HIGH
        elif choice == "2":
            return Priority.MEDIUM
        elif choice == "3":
            return Priority.LOW
        else:
            print("Please enter 1, 2, or 3: ", end="", flush=True)


def get_tag_for_filter() -> str:
    """Get tag string from user for filtering.

    Returns:
        Tag string to filter by
    """
    return input().strip()


def get_sort_choice() -> str:
    """Get sort choice from user.

    Returns:
        Sort order string: "alphabetical", "priority", or "creation"
    """
    while True:
        choice = input().strip()
        if choice in ["1", "2", "3"]:
            if choice == "1":
                return "alphabetical"
            elif choice == "2":
                return "priority"
            else:
                return "creation"
        else:
            print("Please enter 1, 2, or 3: ", end="", flush=True)


def get_update_field() -> str:
    """Get update field choice from user.

    Returns:
        Field to update: "title", "description", "priority", "tags", "due_date", "reminder", "recurrence", or "all"
    """
    while True:
        choice = input().strip()
        if choice in ["1", "2", "3", "4", "5", "6", "7", "8"]:
            fields = ["title", "description", "priority", "tags", "due_date", "reminder", "recurrence", "all"]
            return fields[int(choice) - 1]
        else:
            print("Please enter 1, 2, 3, 4, 5, 6, 7, or 8: ", end="", flush=True)


def confirm_delete() -> bool:
    """Confirm deletion with user.

    Returns:
        True if confirmed, False otherwise
    """
    while True:
        response = input().strip().lower()
        if response in ["y", "yes"]:
            return True
        elif response in ["n", "no"]:
            return False
        else:
            print("Please enter 'y' or 'n': ", end="", flush=True)


def get_due_date_input() -> Optional[datetime]:
    """Get and validate due date input from user.

    Returns:
        Parsed datetime or None (for no due date)

    Formats accepted:
    - Empty: No due date (returns None)
    - YYYY-MM-DD: Date only
    - YYYY-MM-DD HH:MM: Date with time
    """
    print("Due date (YYYY-MM-DD or YYYY-MM-DD HH:MM, or empty for none): ", end="", flush=True)
    while True:
        date_str = input().strip()
        is_valid, due_date, error = validate_due_date(date_str)
        if is_valid:
            return due_date
        else:
            print(f"{error}. Please try again: ", end="", flush=True)


def get_reminder_input(due_date: Optional[datetime]) -> Optional[datetime]:
    """Get and validate reminder time input from user.

    Args:
        due_date: The task's due date (required for reminder)

    Returns:
        Parsed datetime or None (for no reminder)

    Formats accepted:
    - Empty: No reminder (returns None)
    - Nh: N hours before due date (e.g., "2h")
    - Nm: N minutes before due date (e.g., "30m")
    - Nd: N days before due date (e.g., "1d")
    - YYYY-MM-DD HH:MM: Absolute datetime
    """
    if due_date is None:
        print("Set a due date first before adding a reminder.")
        return None

    print("Reminder (e.g., '30m' for 30 min before, '2h' for 2 hours before, '1d' for 1 day before, or YYYY-MM-DD HH:MM): ", end="", flush=True)

    while True:
        input_str = input().strip()
        if not input_str:
            return None

        # Check for relative time pattern (e.g., "30m", "2h", "1d")
        import re
        relative_pattern = re.match(r'^(\d+)([mhd])$', input_str.lower())

        if relative_pattern:
            value = int(relative_pattern.group(1))
            unit = relative_pattern.group(2)

            if unit == 'm':
                delta_seconds = value * 60
            elif unit == 'h':
                delta_seconds = value * 3600
            elif unit == 'd':
                delta_seconds = value * 86400
            else:
                print("Invalid time unit. Use m (minutes), h (hours), or d (days): ", end="", flush=True)
                continue

            # Calculate reminder time
            reminder_time = datetime.fromtimestamp(
                due_date.timestamp() - delta_seconds,
                tz=due_date.tzinfo
            )

            # Validate
            if reminder_time >= due_date:
                print("Reminder must be before the due date. Try a longer time: ", end="", flush=True)
                continue

            return reminder_time

        # Try absolute datetime format
        try:
            reminder_time = datetime.strptime(input_str, "%Y-%m-%d %H:%M")
            # Make timezone-aware if due_date is
            if due_date.tzinfo is not None:
                reminder_time = reminder_time.replace(tzinfo=due_date.tzinfo)

            # Validate
            is_valid, error = validate_reminder(reminder_time, due_date)
            if is_valid:
                return reminder_time
            else:
                print(f"{error}. Please try again: ", end="", flush=True)
        except ValueError:
            print("Invalid format. Use Nh (hours), Nm (minutes), Nd (days), or YYYY-MM-DD HH:MM: ", end="", flush=True)


def get_recurrence_choice() -> RecurrencePattern:
    """Get recurrence pattern choice from user.

    Returns:
        RecurrencePattern enum value
    """
    while True:
        choice = input().strip()
        if choice == "1":
            return RecurrencePattern.DAILY
        elif choice == "2":
            return RecurrencePattern.WEEKLY
        elif choice == "3":
            return RecurrencePattern.MONTHLY
        elif choice == "4":
            return RecurrencePattern.NONE
        else:
            print("Please enter 1 (Daily), 2 (Weekly), 3 (Monthly), or 4 (None): ", end="", flush=True)


def get_due_date_status_choice() -> str:
    """Get filter type choice for due date status.

    Returns:
        Filter status string: "overdue", "today", "upcoming", or "none"
    """
    while True:
        choice = input().strip()
        if choice == "1":
            return "overdue"
        elif choice == "2":
            return "today"
        elif choice == "3":
            return "upcoming"
        elif choice == "4":
            return "none"
        else:
            print("Please enter 1 (Overdue), 2 (Today), 3 (Upcoming), or 4 (No due date): ", end="", flush=True)


def get_sort_by_due_date_choice() -> str:
    """Get sort choice for due date.

    Returns:
        Sort order string: "due_date" or "due_date_desc"
    """
    while True:
        choice = input().strip()
        if choice == "1":
            return "due_date"
        elif choice == "2":
            return "due_date_desc"
        else:
            print("Please enter 1 (Earliest first) or 2 (Latest first): ", end="", flush=True)
