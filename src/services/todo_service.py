"""
TodoService for Phase I Todo application.

Implements in-memory CRUD operations with sequential, non-reusable task IDs.
Supports search, filter, and sort functionality.
"""
from datetime import datetime, timezone
from typing import List, Optional, Dict, Any, Tuple
from src.models.task import Task, Priority, Status
from src.lib.validators import validate_title, parse_tags
from src.lib.time_utils import calculate_next_due_date
from src.models.enums import RecurrencePattern


class TodoService:
    """Service for managing in-memory task storage.

    Attributes:
        _tasks: Private list storing all tasks in creation order
        _next_id: Counter for sequential task IDs (never reused)
        _current_filter: Current filter criteria (None means no filter)
        _current_sort: Current sort criteria (default: creation order)
    """

    def __init__(self):
        """Initialize empty task storage."""
        self._tasks: List[Task] = []
        self._next_id: int = 1
        self._current_filter: Optional[Dict[str, Any]] = None
        self._current_sort: str = "creation"  # alphabetical, priority, creation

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
        """Add a new task to the list.

        Args:
            title: Task description (1-200 characters)
            description: Optional detailed description
            priority: Priority level (High/Medium/Low, defaults to Medium)
            tags: Optional list of tags
            due_date: Optional deadline for the task
            reminder_time: Optional reminder time
            is_recurring: Whether task should recur
            recurrence_pattern: Recurrence pattern if is_recurring

        Returns:
            Created Task object

        Raises:
            ValueError: If title validation fails
        """
        # Validate title
        is_valid, error = validate_title(title)
        if not is_valid:
            raise ValueError(error)

        task = Task(
            id=self._next_id,
            title=title,
            description=description,
            priority=priority,
            tags=tags if tags is not None else [],
            status=Status.INCOMPLETE,
            due_date=due_date,
            reminder_time=reminder_time,
            is_recurring=is_recurring,
            recurrence_pattern=recurrence_pattern,
        )
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks in creation order.

        Returns:
            List of all tasks (empty list if no tasks exist)
        """
        return self._tasks.copy()

    def get_task_by_id(self, task_id: int) -> Task:
        """Get a specific task by ID.

        Args:
            task_id: Unique task identifier

        Returns:
            Task object with matching ID

        Raises:
            ValueError: If task ID not found
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        raise ValueError(f"Task with ID {task_id} not found")

    def update_task(
        self,
        task_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None,
        priority: Optional[Priority] = None,
        tags: Optional[List[str]] = None,
        due_date: Optional[datetime] = None,
        reminder_time: Optional[datetime] = None,
        is_recurring: Optional[bool] = None,
        recurrence_pattern: Optional[RecurrencePattern] = None,
    ) -> Task:
        """Update an existing task's fields.

        Args:
            task_id: Unique task identifier
            title: New task title (optional)
            description: New task description (optional)
            priority: New priority level (optional)
            tags: New tags list (optional)
            due_date: New due date (None clears) (optional)
            reminder_time: New reminder time (None clears) (optional)
            is_recurring: Recurrence flag (optional)
            recurrence_pattern: Recurrence pattern (optional)

        Returns:
            Updated Task object

        Raises:
            ValueError: If task ID not found or validation fails
        """
        task = self.get_task_by_id(task_id)

        # Update title if provided
        if title is not None:
            is_valid, error = validate_title(title)
            if not is_valid:
                raise ValueError(error)
            task.title = title

        # Update description if provided
        if description is not None:
            task.description = description

        # Update priority if provided
        if priority is not None:
            task.priority = priority

        # Update tags if provided
        if tags is not None:
            task.tags = tags

        # Update due date if provided
        if due_date is not None:
            task.due_date = due_date

        # Update reminder time if provided
        if reminder_time is not None:
            task.reminder_time = reminder_time
            task.reminder_acknowledged = False  # Reset acknowledgment on new reminder

        # Update is_recurring if provided
        if is_recurring is not None:
            task.is_recurring = is_recurring

        # Update recurrence pattern if provided
        if recurrence_pattern is not None:
            task.recurrence_pattern = recurrence_pattern

        return task

    def delete_task(self, task_id: int) -> Task:
        """Delete a task from the list.

        Args:
            task_id: Unique task identifier

        Returns:
            Deleted Task object

        Raises:
            ValueError: If task ID not found

        Note:
            Task IDs are never reused after deletion
        """
        task = self.get_task_by_id(task_id)
        self._tasks.remove(task)
        return task

    def mark_complete(self, task_id: int) -> Task:
        """Mark a task as complete.

        Args:
            task_id: Unique task identifier

        Returns:
            Updated Task object

        Raises:
            ValueError: If task ID not found
        """
        task = self.get_task_by_id(task_id)
        if task.status == Status.COMPLETE:
            raise ValueError(f"Task {task_id} is already complete")
        task.mark_complete()
        return task

    def mark_incomplete(self, task_id: int) -> Task:
        """Mark a task as incomplete.

        Args:
            task_id: Unique task identifier

        Returns:
            Updated Task object

        Raises:
            ValueError: If task ID not found
        """
        task = self.get_task_by_id(task_id)
        if task.status == Status.INCOMPLETE:
            raise ValueError(f"Task {task_id} is already incomplete")
        task.mark_incomplete()
        return task

    def set_task_due_date(self, task_id: int, due_date: Optional[datetime]) -> Task:
        """Set or clear the due date for a task.

        Args:
            task_id: Unique task identifier
            due_date: Due date/time or None to clear

        Returns:
            Updated Task object

        Raises:
            ValueError: If task ID not found
        """
        task = self.get_task_by_id(task_id)
        task.due_date = due_date
        return task

    def set_task_reminder(self, task_id: int, reminder_time: Optional[datetime]) -> Task:
        """Set or clear the reminder time for a task.

        Args:
            task_id: Unique task identifier
            reminder_time: Reminder trigger time or None to clear

        Returns:
            Updated Task object

        Raises:
            ValueError: If task ID not found or reminder is after due date
        """
        task = self.get_task_by_id(task_id)

        if reminder_time is None:
            task.reminder_time = None
            task.reminder_acknowledged = False
            return task

        # Validate: task must have a due date to set a reminder
        if task.due_date is None:
            raise ValueError("Set a due date before adding a reminder")

        # Validate: reminder must be before due date
        if reminder_time >= task.due_date:
            raise ValueError("Reminder must be before the due date")

        task.reminder_time = reminder_time
        task.reminder_acknowledged = False
        return task

    def acknowledge_reminder(self, task_id: int) -> Task:
        """Mark a reminder as acknowledged/dismissed.

        Args:
            task_id: Unique task identifier

        Returns:
            Updated Task object

        Raises:
            ValueError: If task ID not found or task has no reminder
        """
        task = self.get_task_by_id(task_id)
        if task.reminder_time is None:
            raise ValueError(f"Task {task_id} has no reminder to acknowledge")
        task.reminder_acknowledged = True
        return task

    def get_tasks_with_pending_reminders(self) -> List[Task]:
        """Get all tasks with reminders that have triggered but not been acknowledged.

        Returns:
            List of tasks with pending reminders
        """
        pending = []
        now = datetime.now(timezone.utc)
        for task in self._tasks:
            if (task.reminder_time is not None and
                not task.reminder_acknowledged and
                now >= task.reminder_time):
                pending.append(task)
        return pending

    def check_and_trigger_reminders(self) -> List[Task]:
        """Check all tasks and return those with pending reminders.

        Returns:
            List of tasks with pending reminders to display
        """
        return self.get_tasks_with_pending_reminders()

    def set_recurrence(
        self,
        task_id: int,
        is_recurring: bool,
        pattern: RecurrencePattern
    ) -> Task:
        """Configure recurrence settings for a task.

        Args:
            task_id: Unique task identifier
            is_recurring: Whether task should recur
            pattern: Recurrence pattern (Daily/Weekly/Monthly)

        Returns:
            Updated Task object

        Raises:
            ValueError: If task ID not found or invalid pattern for recurring
        """
        task = self.get_task_by_id(task_id)

        if is_recurring and pattern == RecurrencePattern.NONE:
            raise ValueError("Cannot set recurring without a pattern")

        task.is_recurring = is_recurring
        task.recurrence_pattern = pattern
        return task

    def _calculate_next_due_date(
        self,
        current_due_date: Optional[datetime],
        pattern: RecurrencePattern
    ) -> Optional[datetime]:
        """Calculate the next due date based on recurrence pattern.

        Args:
            current_due_date: Current or reference due date (can be None)
            pattern: Recurrence pattern

        Returns:
            Next calculated due date, or None if current_due_date is None
        """
        if current_due_date is None:
            return None

        if pattern == RecurrencePattern.DAILY:
            return current_due_date.replace(
                day=current_due_date.day + 1,
                hour=current_due_date.hour,
                minute=current_due_date.minute,
                second=0,
                microsecond=0
            )
        elif pattern == RecurrencePattern.WEEKLY:
            return current_due_date.replace(
                day=current_due_date.day + 7,
                hour=current_due_date.hour,
                minute=current_due_date.minute,
                second=0,
                microsecond=0
            )
        elif pattern == RecurrencePattern.MONTHLY:
            import calendar
            year = current_due_date.year
            month = current_due_date.month

            if month == 12:
                year += 1
                month = 1
            else:
                month += 1

            _, last_day = calendar.monthrange(year, month)
            day = min(current_due_date.day, last_day)

            return current_due_date.replace(
                year=year,
                month=month,
                day=day,
                hour=current_due_date.hour,
                minute=current_due_date.minute,
                second=0,
                microsecond=0
            )
        else:
            return None

    def mark_complete(self, task_id: int) -> Tuple[Task, Optional[Task]]:
        """Mark a task as complete.

        If the task is recurring, creates a new instance with the next due date.

        Args:
            task_id: Unique task identifier

        Returns:
            Tuple of (completed_task, new_instance_or_None)

        Raises:
            ValueError: If task ID not found
        """
        task = self.get_task_by_id(task_id)
        if task.status == Status.COMPLETE:
            raise ValueError(f"Task {task_id} is already complete")

        # Mark current task complete
        task.mark_complete()

        new_instance = None
        # Handle recurring task - create next instance
        if task.is_recurring and task.recurrence_pattern != RecurrencePattern.NONE:
            next_due = self._calculate_next_due_date(task.due_date, task.recurrence_pattern)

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

    def get_recurring_chain(self, original_task_id: int) -> List[Task]:
        """Get all instances of a recurring task.

        Args:
            original_task_id: The ID of the original recurring task

        Returns:
            List of all tasks in the recurring chain (including original)
        """
        chain = []
        for task in self._tasks:
            if task.id == original_task_id or task.original_task_id == original_task_id:
                chain.append(task)
        return sorted(chain, key=lambda t: t.created_at)

    def filter_by_due_date_status(self, status: str) -> List[Task]:
        """Filter tasks by their due date status.

        Args:
            status: Filter status - "overdue", "today", "upcoming", or "none"

        Returns:
            List of tasks matching the filter criteria

        Raises:
            ValueError: If invalid status provided
        """
        now = datetime.now(timezone.utc)
        today = now.date()

        results = []
        for task in self._tasks:
            if status == "overdue":
                if task.due_date is not None and now > task.due_date:
                    results.append(task)
            elif status == "today":
                if task.due_date is not None and task.due_date.date() == today:
                    results.append(task)
            elif status == "upcoming":
                if task.due_date is not None and task.due_date.date() > today:
                    results.append(task)
            elif status == "none":
                if task.due_date is None:
                    results.append(task)
            else:
                raise ValueError(f"Invalid due date status: {status}")
        return results

    def sort_by_due_date(self, tasks: List[Task], ascending: bool = True) -> List[Task]:
        """Sort tasks by due date.

        Args:
            tasks: List of tasks to sort
            ascending: True for earliest first, False for latest first

        Returns:
            Sorted list of tasks (tasks without due dates go at end)
        """
        sorted_tasks = sorted(
            tasks,
            key=lambda t: t.due_date if t.due_date else datetime.max.replace(tzinfo=timezone.utc)
        )

        if not ascending:
            sorted_tasks.reverse()

        return sorted_tasks

    def search_tasks(self, keyword: str) -> List[Task]:
        """Search tasks by keyword in title, description, or tags.

        Args:
            keyword: Search term (case-insensitive)

        Returns:
            List of matching tasks
        """
        if not keyword.strip():
            return self._tasks.copy()

        keyword_lower = keyword.lower()
        results = []
        for task in self._tasks:
            # Search in title
            if keyword_lower in task.title.lower():
                results.append(task)
                continue
            # Search in description
            if keyword_lower in task.description.lower():
                results.append(task)
                continue
            # Search in tags
            for tag in task.tags:
                if keyword_lower in tag.lower():
                    results.append(task)
                    break
        return results

    def filter_tasks(
        self,
        status: Optional[Status] = None,
        priority: Optional[Priority] = None,
        tag: Optional[str] = None,
        due_date_status: Optional[str] = None,
    ) -> List[Task]:
        """Filter tasks by criteria.

        Args:
            status: Filter by completion status
            priority: Filter by priority level
            tag: Filter by tag (case-insensitive, partial match)
            due_date_status: Filter by due date status ("overdue", "today", "upcoming", "none")

        Returns:
            List of filtered tasks
        """
        now = datetime.now(timezone.utc)
        today = now.date()

        results = []
        for task in self._tasks:
            # Check status
            if status is not None and task.status != status:
                continue
            # Check priority
            if priority is not None and task.priority != priority:
                continue
            # Check tag
            if tag is not None:
                tag_lower = tag.lower()
                tag_found = False
                for task_tag in task.tags:
                    if tag_lower in task_tag.lower():
                        tag_found = True
                        break
                if not tag_found:
                    continue
            # Check due date status
            if due_date_status is not None:
                if due_date_status == "overdue":
                    if task.due_date is None or now <= task.due_date:
                        continue
                elif due_date_status == "today":
                    if task.due_date is None or task.due_date.date() != today:
                        continue
                elif due_date_status == "upcoming":
                    if task.due_date is None or task.due_date.date() <= today:
                        continue
                elif due_date_status == "none":
                    if task.due_date is not None:
                        continue
            results.append(task)
        return results

    def sort_tasks(self, sort_by: str) -> List[Task]:
        """Sort tasks by criteria.

        Args:
            sort_by: Sort order - "alphabetical", "priority", or "creation"

        Returns:
            Sorted list of tasks (does not modify internal storage)
        """
        sorted_tasks = self._tasks.copy()

        if sort_by == "alphabetical":
            sorted_tasks.sort(key=lambda t: t.title.lower())
        elif sort_by == "priority":
            # High > Medium > Low
            priority_order = {Priority.HIGH: 0, Priority.MEDIUM: 1, Priority.LOW: 2}
            sorted_tasks.sort(key=lambda t: priority_order[t.priority])
        elif sort_by == "creation":
            # Already in creation order, but ensure stable sort
            sorted_tasks.sort(key=lambda t: t.created_at)
        else:
            # Default to creation order
            sorted_tasks.sort(key=lambda t: t.created_at)

        return sorted_tasks

    def set_filter(self, filter_type: str, value: Any = None) -> None:
        """Set the current filter.

        Args:
            filter_type: "status", "priority", "tag", or None to clear
            value: Filter value
        """
        if filter_type is None:
            self._current_filter = None
        elif filter_type == "status":
            self._current_filter = {"status": value}
        elif filter_type == "priority":
            self._current_filter = {"priority": value}
        elif filter_type == "tag":
            self._current_filter = {"tag": value}

    def get_current_filter(self) -> Optional[Dict[str, Any]]:
        """Get the current filter criteria.

        Returns:
            Filter dict or None if no filter
        """
        return self._current_filter

    def clear_filter(self) -> None:
        """Clear the current filter."""
        self._current_filter = None

    def set_sort(self, sort_by: str) -> None:
        """Set the current sort order.

        Args:
            sort_by: "alphabetical", "priority", or "creation"
        """
        self._current_sort = sort_by

    def get_current_sort(self) -> str:
        """Get the current sort order.

        Returns:
            Sort order string
        """
        return self._current_sort

    def get_display_tasks(self) -> List[Task]:
        """Get tasks with current filter and sort applied.

        Returns:
            Filtered and sorted list of tasks for display
        """
        # Apply filter
        if self._current_filter is not None:
            if "status" in self._current_filter:
                tasks = self.filter_tasks(status=self._current_filter["status"])
            elif "priority" in self._current_filter:
                tasks = self.filter_tasks(priority=self._current_filter["priority"])
            elif "tag" in self._current_filter:
                tasks = self.filter_tasks(tag=self._current_filter["tag"])
            else:
                tasks = self._tasks.copy()
        else:
            tasks = self._tasks.copy()

        # Apply sort
        if self._current_sort == "alphabetical":
            tasks.sort(key=lambda t: t.title.lower())
        elif self._current_sort == "priority":
            priority_order = {Priority.HIGH: 0, Priority.MEDIUM: 1, Priority.LOW: 2}
            tasks.sort(key=lambda t: priority_order[t.priority])
        else:  # creation
            tasks.sort(key=lambda t: t.created_at)

        return tasks

    def task_count(self) -> int:
        """Get total number of tasks.

        Returns:
            Number of tasks in the list
        """
        return len(self._tasks)
