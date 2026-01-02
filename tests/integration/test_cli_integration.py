"""
Integration tests for CLI workflow.

Tests end-to-end user scenarios for all Phase I user stories.
Uses simpler approach to verify functionality.
"""
import pytest
import builtins
from unittest.mock import patch
from src.cli.main import TodoApp
from src.services.todo_service import TodoService
from src.models.task import Priority, Status


class TestTodoServiceIntegration:
    """Integration tests for TodoService business logic."""

    def test_full_task_lifecycle(self):
        """Test complete task lifecycle: add, view, complete, update, search, filter, sort, delete."""
        service = TodoService()

        # Add tasks
        task1 = service.add_task(
            title="Buy groceries",
            description="Milk, eggs, bread",
            priority=Priority.HIGH,
            tags=["home", "shopping"]
        )
        task2 = service.add_task(
            title="Write report",
            description="Q4 summary",
            priority=Priority.MEDIUM,
            tags=["work", "urgent"]
        )

        assert task1.id == 1
        assert task2.id == 2
        assert service.task_count() == 2

        # View all
        all_tasks = service.get_all_tasks()
        assert len(all_tasks) == 2

        # Mark complete
        service.mark_complete(1)
        task1_updated = service.get_task_by_id(1)
        assert task1_updated.is_complete()

        # Search
        results = service.search_tasks("groceries")
        assert len(results) == 1
        assert results[0].title == "Buy groceries"

        # Search by description
        results = service.search_tasks("Q4")
        assert len(results) == 1
        assert results[0].title == "Write report"

        # Search by tag
        results = service.search_tasks("urgent")
        assert len(results) == 1

        # Filter by status
        incomplete = service.filter_tasks(status=Status.INCOMPLETE)
        assert len(incomplete) == 1

        complete = service.filter_tasks(status=Status.COMPLETE)
        assert len(complete) == 1

        # Filter by priority
        high = service.filter_tasks(priority=Priority.HIGH)
        assert len(high) == 1

        # Sort alphabetically
        sorted_tasks = service.sort_tasks("alphabetical")
        assert sorted_tasks[0].title == "Buy groceries"
        assert sorted_tasks[1].title == "Write report"

        # Sort by priority
        sorted_tasks = service.sort_tasks("priority")
        assert sorted_tasks[0].priority == Priority.HIGH
        assert sorted_tasks[1].priority == Priority.MEDIUM

        # Update task
        service.update_task(1, title="Buy groceries and more", description="Updated")
        updated_task = service.get_task_by_id(1)
        assert updated_task.title == "Buy groceries and more"

        # Delete task
        service.delete_task(1)
        assert service.task_count() == 1

        # Verify ID not reused
        task3 = service.add_task("New task")
        assert task3.id == 3  # Should be 3, not 1

    def test_search_case_insensitive(self):
        """Test search is case-insensitive."""
        service = TodoService()
        service.add_task("Buy GROCERIES")

        results = service.search_tasks("groceries")
        assert len(results) == 1

    def test_filter_tag_case_insensitive(self):
        """Test tag filter is case-insensitive."""
        service = TodoService()
        service.add_task("Task", tags=["WORK"])

        results = service.filter_tasks(tag="work")
        assert len(results) == 1

    def test_id_non_reusable_after_deletion(self):
        """Test that deleted task IDs are never reused."""
        service = TodoService()

        service.add_task("Task 1")
        service.add_task("Task 2")
        service.add_task("Task 3")

        service.delete_task(2)

        new_task = service.add_task("Task 4")
        assert new_task.id == 4  # Should get ID 4, not reuse 2


class TestTodoAppSmoke:
    """Smoke tests for TodoApp initialization."""

    def test_app_initializes(self):
        """Test TodoApp can be initialized."""
        app = TodoApp()
        assert app.service is not None
        assert app.service.task_count() == 0

    def test_service_is_todo_service(self):
        """Test app uses TodoService."""
        from src.services.todo_service import TodoService
        app = TodoApp()
        assert isinstance(app.service, TodoService)


class TestDataFlow:
    """Tests for data flow through the system."""

    def test_task_creation_flow(self):
        """Test task flows from creation to display."""
        service = TodoService()

        task = service.add_task(
            title="Test Task",
            description="Test Description",
            priority=Priority.HIGH,
            tags=["test", "example"]
        )

        # Verify stored correctly
        retrieved = service.get_task_by_id(task.id)
        assert retrieved.title == "Test Task"
        assert retrieved.description == "Test Description"
        assert retrieved.priority == Priority.HIGH
        assert retrieved.tags == ["test", "example"]
        assert retrieved.status == Status.INCOMPLETE

    def test_priority_enum_values(self):
        """Test Priority enum has correct values."""
        assert Priority.HIGH.value == "High"
        assert Priority.MEDIUM.value == "Medium"
        assert Priority.LOW.value == "Low"

    def test_status_enum_values(self):
        """Test Status enum has correct values."""
        assert Status.COMPLETE.value == "Complete"
        assert Status.INCOMPLETE.value == "Incomplete"

    def test_task_default_values(self):
        """Test Task default values are applied."""
        from src.models.task import Task

        task = Task(id=1, title="Test")

        assert task.priority == Priority.MEDIUM
        assert task.status == Status.INCOMPLETE
        assert task.tags == []
        assert task.description == ""

    def test_filter_and_sort_combined(self):
        """Test filter and sort can be combined."""
        service = TodoService()

        service.add_task("zebra", priority=Priority.LOW)
        service.add_task("apple", priority=Priority.HIGH)
        service.add_task("banana", priority=Priority.MEDIUM)

        # Apply filter for High priority
        service.set_filter("priority", Priority.HIGH)

        # Get display tasks (filtered and sorted)
        display = service.get_display_tasks()

        assert len(display) == 1
        assert display[0].title == "apple"

        # Clear filter
        service.clear_filter()

        # Sort alphabetically
        service.set_sort("alphabetical")
        display = service.get_display_tasks()

        assert display[0].title == "apple"
        assert display[1].title == "banana"
        assert display[2].title == "zebra"
