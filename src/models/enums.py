"""
Enums for the Todo application.

Contains Priority, Status, and RecurrencePattern enums.
"""
from enum import Enum


class Priority(Enum):
    """Task priority levels."""
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"


class Status(Enum):
    """Task completion status."""
    COMPLETE = "Complete"
    INCOMPLETE = "Incomplete"


class RecurrencePattern(Enum):
    """Recurrence frequency for tasks."""
    NONE = "None"
    DAILY = "Daily"
    WEEKLY = "Weekly"
    MONTHLY = "Monthly"
