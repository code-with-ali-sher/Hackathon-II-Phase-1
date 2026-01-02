"""
Menu display functions for Phase I Todo application.
"""


def display_main_menu() -> None:
    """Display the main menu options.

    Prints formatted menu with numbered options 1-14.
    """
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
    """Display the filter submenu options.

    Prints formatted menu with numbered options 1-6.
    """
    print("\n=== Filter Tasks ===\n")
    print("1. By Status (Complete/Incomplete)")
    print("2. By Priority (High/Medium/Low)")
    print("3. By Tag")
    print("4. By Due Date Status")
    print("5. Clear Filter (show all)")
    print("6. Back to Main Menu\n")
    print("Enter choice (1-6): ", end="", flush=True)


def display_due_date_filter_menu() -> None:
    """Display the due date filter submenu options."""
    print("\n=== Filter by Due Date ===\n")
    print("1. Overdue")
    print("2. Due Today")
    print("3. Upcoming")
    print("4. No Due Date")
    print("5. Back\n")
    print("Enter choice (1-5): ", end="", flush=True)


def display_sort_menu() -> None:
    """Display the sort submenu options.

    Prints formatted menu with numbered options 1-5.
    """
    print("\n=== Sort Tasks ===\n")
    print("1. Alphabetical (by title)")
    print("2. Priority (High > Medium > Low)")
    print("3. Creation Order (default)")
    print("4. Due Date")
    print("5. Back to Main Menu\n")
    print("Enter choice (1-5): ", end="", flush=True)


def display_status_menu() -> None:
    """Display status selection options."""
    print("\n=== Select Status ===\n")
    print("1. Incomplete")
    print("2. Complete\n")
    print("Enter choice (1-2): ", end="", flush=True)


def display_priority_menu() -> None:
    """Display priority selection options."""
    print("\n=== Select Priority ===\n")
    print("1. High")
    print("2. Medium")
    print("3. Low\n")
    print("Enter choice (1-3): ", end="", flush=True)


def display_update_menu() -> None:
    """Display update field selection options."""
    print("\n=== Update Task ===\n")
    print("1. Title")
    print("2. Description")
    print("3. Priority")
    print("4. Tags")
    print("5. Due Date")
    print("6. Reminder")
    print("7. Recurrence")
    print("8. All Fields\n")
    print("Enter choice (1-8): ", end="", flush=True)


def display_recurrence_menu() -> None:
    """Display recurrence pattern selection options."""
    print("\n=== Recurrence Pattern ===\n")
    print("1. Daily")
    print("2. Weekly")
    print("3. Monthly")
    print("4. None (not recurring)\n")
    print("Enter choice (1-4): ", end="", flush=True)
