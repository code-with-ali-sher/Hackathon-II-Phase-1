"""
Main application entry point for Phase I Todo application.

Implements menu-driven console interface with user input handling.
"""
import sys
import os

# Add project root to Python path for imports
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
project_root = os.path.dirname(parent_dir)
if project_root not in sys.path:
    sys.path.insert(0, project_root)

# Now import from src package
from src.services.todo_service import TodoService
from src.models.task import Priority, Status
from src.models.enums import RecurrencePattern
from src.cli import menu, input as cli_input, output as cli_output


class TodoApp:
    """Main application controller."""

    def __init__(self):
        """Initialize application with TodoService."""
        self.service = TodoService()

    def run(self):
        """Run the main application loop.

        Displays menu, handles user input, routes to appropriate handlers.
        Exits on user request or keyboard interrupt.
        """
        try:
            while True:
                cli_output.display_main_menu()

                try:
                    choice = cli_input.get_menu_choice(1, 14)

                    # Route to appropriate handler
                    if choice == 1:
                        self.handle_add_task()
                    elif choice == 2:
                        self.handle_view_tasks()
                    elif choice == 3:
                        self.handle_mark_complete()
                    elif choice == 4:
                        self.handle_mark_incomplete()
                    elif choice == 5:
                        self.handle_update_task()
                    elif choice == 6:
                        self.handle_delete_task()
                    elif choice == 7:
                        self.handle_search_tasks()
                    elif choice == 8:
                        self.handle_filter_tasks()
                    elif choice == 9:
                        self.handle_sort_tasks()
                    elif choice == 10:
                        self.handle_set_due_date()
                    elif choice == 11:
                        self.handle_set_reminder()
                    elif choice == 12:
                        self.handle_manage_recurrence()
                    elif choice == 13:
                        self.handle_check_reminders()
                    elif choice == 14:
                        cli_output.display_goodbye()
                        break

                except ValueError as e:
                    cli_output.display_error(str(e))

        except KeyboardInterrupt:
            cli_output.display_goodbye()
            sys.exit(0)

    def handle_add_task(self):
        """Handle Add Task menu option.

        Prompts for task title, description, priority, tags, due date, reminder, and recurrence.
        Validates all inputs and adds task.
        """
        cli_output.display_info("--- Add Task ---")

        # Get title (required)
        cli_output.display_info("Enter task title (required): ")
        title = cli_input.get_task_title()

        # Get description (optional)
        cli_output.display_info("Enter description (optional, press Enter to skip): ")
        description = cli_input.get_task_description()

        # Get priority (optional, defaults to Medium)
        cli_output.display_info("Enter priority (High/Medium/Low, default: Medium): ")
        priority = cli_input.get_priority_input()

        # Get tags (optional)
        cli_output.display_info("Enter tags (comma-separated, optional): ")
        tags = cli_input.get_tags_input()

        # Get due date (optional)
        cli_output.display_info("Enter due date (YYYY-MM-DD or YYYY-MM-DD HH:MM, or empty for none): ")
        due_date = cli_input.get_due_date_input()

        # Get reminder (optional, only if due date set)
        reminder_time = None
        if due_date is not None:
            reminder_time = cli_input.get_reminder_input(due_date)

        # Get recurrence (optional)
        cli_output.display_info("Make task recurring? (1=Daily, 2=Weekly, 3=Monthly, 4=None): ")
        recurrence_pattern = cli_input.get_recurrence_choice()

        is_recurring = recurrence_pattern != RecurrencePattern.NONE

        try:
            task = self.service.add_task(
                title=title,
                description=description,
                priority=priority,
                tags=tags,
                due_date=due_date,
                reminder_time=reminder_time,
                is_recurring=is_recurring,
                recurrence_pattern=recurrence_pattern
            )
            cli_output.display_task_added(task.id)
        except ValueError as e:
            cli_output.display_error(str(e))

    def handle_view_tasks(self):
        """Handle View Task List menu option.

        Displays all tasks with current filter and sort applied.
        Also shows pending reminders if any.
        """
        cli_output.display_info("=== Task List ===")

        # Check for pending reminders
        pending_reminders = self.service.get_tasks_with_pending_reminders()
        if pending_reminders:
            cli_output.display_pending_reminders(pending_reminders)

        tasks = self.service.get_display_tasks()

        if not tasks:
            cli_output.display_no_tasks()
        else:
            cli_output.display_task_list(tasks)
            cli_output.display_tasks_count(len(tasks))

    def handle_mark_complete(self):
        """Handle Mark Task Complete menu option.

        Prompts for task ID, validates, and marks as complete.
        If task is recurring, creates a new instance.
        """
        cli_output.display_info("--- Mark Task Complete ---")

        if self.service.task_count() == 0:
            cli_output.display_error("No tasks found")
            return

        cli_output.display_info("Enter task ID: ")
        task_id = cli_input.get_task_id()

        try:
            completed_task, new_instance = self.service.mark_complete(task_id)
            cli_output.display_success(f"Task {task_id} marked as complete")

            # If recurring task created a new instance
            if new_instance:
                cli_output.display_success(f"New recurring task created (ID: {new_instance.id})")

        except ValueError as e:
            cli_output.display_error(str(e))

    def handle_mark_incomplete(self):
        """Handle Mark Task Incomplete menu option.

        Prompts for task ID, validates, and marks as incomplete.
        """
        cli_output.display_info("--- Mark Task Incomplete ---")

        if self.service.task_count() == 0:
            cli_output.display_error("No tasks found")
            return

        cli_output.display_info("Enter task ID: ")
        task_id = cli_input.get_task_id()

        try:
            self.service.mark_incomplete(task_id)
            cli_output.display_success("Task marked as incomplete")
        except ValueError as e:
            cli_output.display_error(str(e))

    def handle_update_task(self):
        """Handle Update Task menu option.

        Prompts for task ID, selects field to update, and updates task.
        """
        cli_output.display_info("--- Update Task ---")

        if self.service.task_count() == 0:
            cli_output.display_error("No tasks found")
            return

        cli_output.display_info("Enter task ID: ")
        task_id = cli_input.get_task_id()

        # Verify task exists
        try:
            task = self.service.get_task_by_id(task_id)
        except ValueError:
            cli_output.display_error(f"Task with ID {task_id} not found")
            return

        # Show update menu
        menu.display_update_menu()
        field_choice = cli_input.get_update_field()

        try:
            if field_choice == "title":
                cli_output.display_info("Enter new title: ")
                new_title = cli_input.get_task_title()
                self.service.update_task(task_id, title=new_title)
                cli_output.display_success("Task title updated")

            elif field_choice == "description":
                cli_output.display_info("Enter new description: ")
                new_desc = cli_input.get_task_description()
                self.service.update_task(task_id, description=new_desc)
                cli_output.display_success("Task description updated")

            elif field_choice == "priority":
                cli_output.display_info("Enter new priority (High/Medium/Low): ")
                new_priority = cli_input.get_priority_input()
                self.service.update_task(task_id, priority=new_priority)
                cli_output.display_success("Task priority updated")

            elif field_choice == "tags":
                cli_output.display_info("Enter new tags (comma-separated): ")
                new_tags = cli_input.get_tags_input()
                self.service.update_task(task_id, tags=new_tags)
                cli_output.display_success("Task tags updated")

            elif field_choice == "due_date":
                cli_output.display_info("Enter new due date (YYYY-MM-DD or YYYY-MM-DD HH:MM, or empty to clear): ")
                new_due_date = cli_input.get_due_date_input()
                self.service.set_task_due_date(task_id, new_due_date)
                cli_output.display_success("Task due date updated")

            elif field_choice == "reminder":
                task = self.service.get_task_by_id(task_id)
                cli_output.display_info("Enter new reminder: ")
                new_reminder = cli_input.get_reminder_input(task.due_date)
                self.service.set_task_reminder(task_id, new_reminder)
                cli_output.display_success("Task reminder updated")

            elif field_choice == "recurrence":
                cli_output.display_info("Set recurrence pattern (1=Daily, 2=Weekly, 3=Monthly, 4=None): ")
                pattern = cli_input.get_recurrence_choice()
                is_recurring = pattern != RecurrencePattern.NONE
                self.service.set_recurrence(task_id, is_recurring, pattern)
                cli_output.display_success("Task recurrence updated")

            elif field_choice == "all":
                cli_output.display_info("Enter new title: ")
                new_title = cli_input.get_task_title()
                cli_output.display_info("Enter new description: ")
                new_desc = cli_input.get_task_description()
                cli_output.display_info("Enter new priority (High/Medium/Low): ")
                new_priority = cli_input.get_priority_input()
                cli_output.display_info("Enter new tags (comma-separated): ")
                new_tags = cli_input.get_tags_input()
                self.service.update_task(
                    task_id,
                    title=new_title,
                    description=new_desc,
                    priority=new_priority,
                    tags=new_tags
                )
                cli_output.display_success("Task updated with all fields")

        except ValueError as e:
            cli_output.display_error(str(e))

    def handle_set_due_date(self):
        """Handle Set Due Date menu option."""
        cli_output.display_info("--- Set Due Date ---")

        if self.service.task_count() == 0:
            cli_output.display_error("No tasks found")
            return

        cli_output.display_info("Enter task ID: ")
        task_id = cli_input.get_task_id()

        # Verify task exists
        try:
            task = self.service.get_task_by_id(task_id)
        except ValueError:
            cli_output.display_error(f"Task with ID {task_id} not found")
            return

        cli_output.display_info("Enter due date (YYYY-MM-DD or YYYY-MM-DD HH:MM, or empty to clear): ")
        due_date = cli_input.get_due_date_input()

        try:
            self.service.set_task_due_date(task_id, due_date)
            if due_date:
                cli_output.display_success(f"Due date set for Task {task_id}")
            else:
                cli_output.display_success(f"Due date cleared for Task {task_id}")
        except ValueError as e:
            cli_output.display_error(str(e))

    def handle_set_reminder(self):
        """Handle Set Reminder menu option."""
        cli_output.display_info("--- Set Reminder ---")

        if self.service.task_count() == 0:
            cli_output.display_error("No tasks found")
            return

        cli_output.display_info("Enter task ID: ")
        task_id = cli_input.get_task_id()

        # Verify task exists and get due date
        try:
            task = self.service.get_task_by_id(task_id)
        except ValueError:
            cli_output.display_error(f"Task with ID {task_id} not found")
            return

        if task.due_date is None:
            cli_output.display_error("Task must have a due date before setting a reminder")
            return

        cli_output.display_info("Enter reminder time: ")
        reminder_time = cli_input.get_reminder_input(task.due_date)

        if reminder_time is None:
            cli_output.display_info("Reminder cleared")
            return

        try:
            self.service.set_task_reminder(task_id, reminder_time)
            cli_output.display_success(f"Reminder set for Task {task_id}")
        except ValueError as e:
            cli_output.display_error(str(e))

    def handle_manage_recurrence(self):
        """Handle Manage Recurrence menu option."""
        cli_output.display_info("--- Manage Recurrence ---")

        if self.service.task_count() == 0:
            cli_output.display_error("No tasks found")
            return

        cli_output.display_info("Enter task ID: ")
        task_id = cli_input.get_task_id()

        # Verify task exists
        try:
            task = self.service.get_task_by_id(task_id)
        except ValueError:
            cli_output.display_error(f"Task with ID {task_id} not found")
            return

        cli_output.display_info("Set recurrence pattern (1=Daily, 2=Weekly, 3=Monthly, 4=None): ")
        pattern = cli_input.get_recurrence_choice()

        try:
            is_recurring = pattern != RecurrencePattern.NONE
            self.service.set_recurrence(task_id, is_recurring, pattern)

            if is_recurring:
                cli_output.display_success(f"Task {task_id} is now set to recur {pattern.value}")
            else:
                cli_output.display_success(f"Recurrence cleared for Task {task_id}")

        except ValueError as e:
            cli_output.display_error(str(e))

    def handle_check_reminders(self):
        """Handle Check Reminders menu option."""
        cli_output.display_info("--- Check Reminders ---")

        pending = self.service.check_and_trigger_reminders()

        if pending:
            cli_output.display_pending_reminders(pending)

            # Offer to acknowledge
            cli_output.display_info("Enter task ID to acknowledge reminder (or press Enter to skip): ")
            try:
                task_id_input = input().strip()
                if task_id_input:
                    task_id = int(task_id_input)
                    try:
                        self.service.acknowledge_reminder(task_id)
                        cli_output.display_success(f"Reminder acknowledged for Task {task_id}")
                    except ValueError as e:
                        cli_output.display_error(str(e))
            except ValueError:
                cli_output.display_error("Invalid task ID")
        else:
            cli_output.display_info("No pending reminders.")

    def handle_delete_task(self):
        """Handle Delete Task menu option.

        Prompts for task ID, confirms deletion, and deletes task.
        """
        cli_output.display_info("--- Delete Task ---")

        if self.service.task_count() == 0:
            cli_output.display_error("No tasks found")
            return

        cli_output.display_info("Enter task ID: ")
        task_id = cli_input.get_task_id()

        # Verify task exists
        try:
            task = self.service.get_task_by_id(task_id)
        except ValueError:
            cli_output.display_error(f"Task with ID {task_id} not found")
            return

        # Confirm deletion
        cli_output.display_info(f"Delete task '{task.title}'? (y/n): ")
        if cli_input.confirm_delete():
            try:
                self.service.delete_task(task_id)
                cli_output.display_success(f"Task {task_id} deleted")
            except ValueError as e:
                cli_output.display_error(str(e))
        else:
            cli_output.display_info("Deletion cancelled")

    def handle_search_tasks(self):
        """Handle Search Tasks menu option.

        Prompts for keyword, searches tasks, and displays results.
        """
        cli_output.display_info("--- Search Tasks ---")

        if self.service.task_count() == 0:
            cli_output.display_error("No tasks found")
            return

        cli_output.display_search_prompt()
        keyword = cli_input.get_search_keyword()

        results = self.service.search_tasks(keyword)

        cli_output.display_search_results(keyword, len(results))

        if results:
            cli_output.display_task_list(results)
        else:
            cli_output.display_info(f"No tasks found matching '{keyword}'")

    def handle_filter_tasks(self):
        """Handle Filter Tasks menu option.

        Displays filter menu and applies selected filter.
        """
        while True:
            cli_output.display_filter_menu()
            choice = cli_input.get_menu_choice(1, 6)

            if choice == 1:  # By Status
                cli_output.display_status_menu()
                status = cli_input.get_status_choice()
                status_name = "Incomplete" if status == Status.INCOMPLETE else "Complete"
                self.service.set_filter("status", status)
                cli_output.display_filter_applied("status", status_name)
                break

            elif choice == 2:  # By Priority
                cli_output.display_priority_menu()
                priority = cli_input.get_priority_choice()
                priority_name = priority.value
                self.service.set_filter("priority", priority)
                cli_output.display_filter_applied("priority", priority_name)
                break

            elif choice == 3:  # By Tag
                cli_output.display_tag_prompt()
                tag = cli_input.get_tag_for_filter()
                if tag:
                    self.service.set_filter("tag", tag)
                    cli_output.display_filter_applied("tag", tag)
                else:
                    cli_output.display_error("Tag cannot be empty")
                break

            elif choice == 4:  # By Due Date Status
                menu.display_due_date_filter_menu()
                due_status = cli_input.get_due_date_status_choice()
                status_names = {
                    "overdue": "Overdue",
                    "today": "Due Today",
                    "upcoming": "Upcoming",
                    "none": "No Due Date"
                }
                self.service.set_filter("due_date_status", due_status)
                cli_output.display_filter_applied("due date status", status_names.get(due_status, due_status))
                break

            elif choice == 5:  # Clear Filter
                self.service.clear_filter()
                cli_output.display_filter_cleared()
                break

            elif choice == 6:  # Back
                break

    def handle_sort_tasks(self):
        """Handle Sort Tasks menu option.

        Displays sort menu and applies selected sort order.
        """
        while True:
            cli_output.display_sort_menu()
            choice = cli_input.get_menu_choice(1, 5)

            if choice == 1:  # Alphabetical
                self.service.set_sort("alphabetical")
                cli_output.display_sort_applied("alphabetical")
                break

            elif choice == 2:  # Priority
                self.service.set_sort("priority")
                cli_output.display_sort_applied("priority")
                break

            elif choice == 3:  # Creation Order
                self.service.set_sort("creation")
                cli_output.display_sort_applied("creation")
                break

            elif choice == 4:  # Due Date
                cli_output.display_info("Sort by due date (1=Earliest first, 2=Latest first): ")
                sort_choice = cli_input.get_sort_by_due_date_choice()
                self.service.set_sort(sort_choice)
                cli_output.display_sort_applied(sort_choice)
                break

            elif choice == 5:  # Back
                break


def main():
    """Application entry point."""
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()
