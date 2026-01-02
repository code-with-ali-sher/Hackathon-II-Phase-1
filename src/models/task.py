"""
Task data model for Phase I Todo application.

Implements Task entity with validation as per spec.md and data-model.md.
"""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import List, Optional

from src.models.enums import Priority, Status, RecurrencePattern


@dataclass
class Task:
    """Represents a single todo item.

    Attributes:
        id: Unique sequential integer (never reused)
        title: Task description (1-200 characters, not empty/whitespace)
        description: Optional detailed description (0-500 characters)
        priority: Priority level (High/Medium/Low, defaults to Medium)
        tags: Optional list of tags for categorization
        status: Completion status (Complete/Incomplete, defaults to Incomplete)
        created_at: Timestamp when task was created
        due_date: Optional deadline (date + optional time)
        reminder_time: Optional reminder trigger time
        reminder_acknowledged: Whether reminder has been acknowledged
        is_recurring: Whether task should recur
        recurrence_pattern: How often to repeat (Daily/Weekly/Monthly)
        original_task_id: Reference to parent recurring task (for instances)

    Raises:
        ValueError: If title validation fails
    """
    id: int
    title: str
    description: str = ""
    priority: Priority = Priority.MEDIUM
    tags: List[str] = field(default_factory=list)
    status: Status = Status.INCOMPLETE
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    # Phase II additions - time-based attributes
    due_date: Optional[datetime] = None
    reminder_time: Optional[datetime] = None
    reminder_acknowledged: bool = False
    is_recurring: bool = False
    recurrence_pattern: RecurrencePattern = RecurrencePattern.NONE
    original_task_id: Optional[int] = None

    def __post_init__(self):
        """Validate task after initialization."""
        self._validate_title()

    def _validate_title(self):
        """Validate task title constraints.

        Raises:
            ValueError: If title is empty, whitespace-only, or too long
        """
        if not self.title or not self.title.strip():
            raise ValueError("Task title cannot be empty")

        if len(self.title) > 200:
            raise ValueError("Task title must be 200 characters or less")

    def mark_complete(self):
        """Mark task as complete."""
        self.status = Status.COMPLETE

    def mark_incomplete(self):
        """Mark task as incomplete."""
        self.status = Status.INCOMPLETE

    def is_complete(self) -> bool:
        """Check if task is complete."""
        return self.status == Status.COMPLETE

    def is_overdue(self) -> bool:
        """Check if task is past its due date.

        Returns:
            True if due_date exists and is in the past, False otherwise.
        """
        if self.due_date is None:
            return False
        return datetime.now(timezone.utc) > self.due_date

    def has_pending_reminder(self) -> bool:
        """Check if task has an unacknowledged reminder that has triggered.

        Returns:
            True if reminder_time exists, not acknowledged, and current time >= reminder_time.
        """
        if self.reminder_time is None:
            return False
        if self.reminder_acknowledged:
            return False
        return datetime.now(timezone.utc) >= self.reminder_time

    def is_recurring_instance(self) -> bool:
        """Check if this is a generated instance of a recurring task.

        Returns:
            True if original_task_id is set (task was created as recurring instance).
        """
        return self.original_task_id is not None

    def to_dict(self) -> dict:
        """Convert task to dictionary representation."""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'priority': self.priority.value,
            'tags': self.tags,
            'status': self.status.value,
            'created_at': self.created_at,
            'due_date': self.due_date,
            'reminder_time': self.reminder_time,
            'reminder_acknowledged': self.reminder_acknowledged,
            'is_recurring': self.is_recurring,
            'recurrence_pattern': self.recurrence_pattern.value,
            'original_task_id': self.original_task_id,
        }
