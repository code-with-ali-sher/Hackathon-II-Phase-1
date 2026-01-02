"""
Unit tests for Task data model.

Tests Task class validation, priority, tags, and state management.
"""
import pytest
from datetime import datetime
from src.models.task import Task, Priority, Status


class TestTaskCreation:
    """Tests for Task creation and validation."""

    def test_task_creation_valid(self):
        """Test creating a task with valid title."""
        task = Task(id=1, title="Buy groceries")
        assert task.id == 1
        assert task.title == "Buy groceries"
        assert task.status == Status.INCOMPLETE
        assert task.priority == Priority.MEDIUM
        assert task.created_at is not None
        assert isinstance(task.created_at, datetime)

    def test_task_creation_empty_title(self):
        """Test creating a task with empty title raises error."""
        with pytest.raises(ValueError, match="cannot be empty"):
            Task(id=1, title="")

    def test_task_creation_whitespace_title(self):
        """Test creating a task with whitespace-only title raises error."""
        with pytest.raises(ValueError, match="cannot be empty"):
            Task(id=1, title="   ")

    def test_task_creation_too_long_title(self):
        """Test creating a task with title >200 characters raises error."""
        long_title = "a" * 201
        with pytest.raises(ValueError, match="200 characters or less"):
            Task(id=1, title=long_title)

    def test_task_creation_with_all_fields(self):
        """Test creating a task with all fields."""
        task = Task(
            id=1,
            title="Buy groceries",
            description="Milk, eggs, bread",
            priority=Priority.HIGH,
            tags=["home", "shopping"]
        )
        assert task.id == 1
        assert task.title == "Buy groceries"
        assert task.description == "Milk, eggs, bread"
        assert task.priority == Priority.HIGH
        assert task.tags == ["home", "shopping"]
        assert task.status == Status.INCOMPLETE

    def test_task_default_priority_medium(self):
        """Test task defaults to Medium priority."""
        task = Task(id=1, title="Test task")
        assert task.priority == Priority.MEDIUM

    def test_task_default_status_incomplete(self):
        """Test task defaults to incomplete status."""
        task = Task(id=1, title="Test task")
        assert task.status == Status.INCOMPLETE
        assert not task.is_complete()

    def test_task_default_tags_empty(self):
        """Test task defaults to empty tags list."""
        task = Task(id=1, title="Test task")
        assert task.tags == []

    def test_task_default_description_empty(self):
        """Test task defaults to empty description."""
        task = Task(id=1, title="Test task")
        assert task.description == ""


class TestTaskStatusTransitions:
    """Tests for task status state transitions."""

    def test_task_mark_complete(self):
        """Test marking task as complete."""
        task = Task(id=1, title="Test task")
        task.mark_complete()
        assert task.status == Status.COMPLETE
        assert task.is_complete()

    def test_task_mark_incomplete(self):
        """Test marking task as incomplete."""
        task = Task(id=1, title="Test task")
        task.mark_complete()
        task.mark_incomplete()
        assert task.status == Status.INCOMPLETE
        assert not task.is_complete()

    def test_task_status_toggle(self):
        """Test toggling task status multiple times."""
        task = Task(id=1, title="Test task")

        # Initially incomplete
        assert not task.is_complete()

        # Mark complete
        task.mark_complete()
        assert task.is_complete()

        # Mark incomplete
        task.mark_incomplete()
        assert not task.is_complete()

        # Mark complete again
        task.mark_complete()
        assert task.is_complete()


class TestTaskPriority:
    """Tests for task priority."""

    def test_priority_enum_values(self):
        """Test Priority enum has correct values."""
        assert Priority.HIGH.value == "High"
        assert Priority.MEDIUM.value == "Medium"
        assert Priority.LOW.value == "Low"

    def test_task_with_high_priority(self):
        """Test task with High priority."""
        task = Task(id=1, title="Urgent task", priority=Priority.HIGH)
        assert task.priority == Priority.HIGH

    def test_task_with_low_priority(self):
        """Test task with Low priority."""
        task = Task(id=1, title="Low priority", priority=Priority.LOW)
        assert task.priority == Priority.LOW


class TestTaskTags:
    """Tests for task tags."""

    def test_task_with_single_tag(self):
        """Test task with single tag."""
        task = Task(id=1, title="Test", tags=["work"])
        assert task.tags == ["work"]

    def test_task_with_multiple_tags(self):
        """Test task with multiple tags."""
        task = Task(id=1, title="Test", tags=["work", "urgent", "project"])
        assert task.tags == ["work", "urgent", "project"]

    def test_task_with_empty_tags(self):
        """Test task with empty tags list."""
        task = Task(id=1, title="Test", tags=[])
        assert task.tags == []


class TestTaskToDict:
    """Tests for Task.to_dict() method."""

    def test_task_to_dict_basic(self):
        """Test converting task to dictionary."""
        task = Task(id=1, title="Test task")
        task_dict = task.to_dict()

        assert isinstance(task_dict, dict)
        assert task_dict['id'] == 1
        assert task_dict['title'] == "Test task"
        assert task_dict['status'] == "Incomplete"
        assert 'created_at' in task_dict

    def test_task_to_dict_full(self):
        """Test converting full task to dictionary."""
        task = Task(
            id=1,
            title="Buy groceries",
            description="Milk, eggs, bread",
            priority=Priority.HIGH,
            tags=["home", "shopping"],
            status=Status.COMPLETE
        )
        task_dict = task.to_dict()

        assert task_dict['id'] == 1
        assert task_dict['title'] == "Buy groceries"
        assert task_dict['description'] == "Milk, eggs, bread"
        assert task_dict['priority'] == "High"
        assert task_dict['tags'] == ["home", "shopping"]
        assert task_dict['status'] == "Complete"
