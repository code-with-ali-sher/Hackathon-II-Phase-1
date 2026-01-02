"""
Unit tests for TodoService.

Tests CRUD operations, ID management, search, filter, sort, and business logic.
"""
import pytest
from src.services.todo_service import TodoService
from src.models.task import Task, Priority, Status


class TestAddTask:
    """Tests for add_task operation."""

    def test_add_task_valid(self):
        """Test adding a valid task."""
        service = TodoService()
        task = service.add_task("Buy groceries")

        assert task.id == 1
        assert task.title == "Buy groceries"
        assert task.status == Status.INCOMPLETE
        assert task.priority == Priority.MEDIUM
        assert service.task_count() == 1

    def test_add_task_sequential_ids(self):
        """Test that tasks get sequential, unique IDs."""
        service = TodoService()

        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")
        task3 = service.add_task("Task 3")

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3
        assert service.task_count() == 3

    def test_add_task_with_all_fields(self):
        """Test adding task with all optional fields."""
        service = TodoService()
        task = service.add_task(
            title="Write report",
            description="Q4 summary",
            priority=Priority.HIGH,
            tags=["work", "urgent"]
        )

        assert task.id == 1
        assert task.title == "Write report"
        assert task.description == "Q4 summary"
        assert task.priority == Priority.HIGH
        assert task.tags == ["work", "urgent"]

    def test_add_task_invalid_title_raises_error(self):
        """Test adding task with invalid title raises ValueError."""
        service = TodoService()

        with pytest.raises(ValueError, match="cannot be empty"):
            service.add_task("")

        with pytest.raises(ValueError, match="200 characters"):
            service.add_task("a" * 201)


class TestGetAllTasks:
    """Tests for get_all_tasks operation."""

    def test_get_all_tasks_empty(self):
        """Test getting tasks when none exist."""
        service = TodoService()
        tasks = service.get_all_tasks()

        assert len(tasks) == 0
        assert tasks == []

    def test_get_all_tasks_with_items(self):
        """Test getting all tasks when tasks exist."""
        service = TodoService()

        service.add_task("Task 1")
        service.add_task("Task 2")
        service.add_task("Task 3")

        tasks = service.get_all_tasks()

        assert len(tasks) == 3
        assert tasks[0].title == "Task 1"
        assert tasks[1].title == "Task 2"
        assert tasks[2].title == "Task 3"

    def test_get_all_tasks_returns_copy(self):
        """Test that get_all_tasks returns a copy, not reference."""
        service = TodoService()

        task = service.add_task("Test task")
        tasks = service.get_all_tasks()

        # Clear returned list
        tasks.clear()

        # Original service should still have the task
        assert service.task_count() == 1


class TestGetTaskById:
    """Tests for get_task_by_id operation."""

    def test_get_task_by_id_exists(self):
        """Test getting task by valid ID."""
        service = TodoService()

        added_task = service.add_task("Test task")
        found_task = service.get_task_by_id(1)

        assert found_task is added_task
        assert found_task.id == 1
        assert found_task.title == "Test task"

    def test_get_task_by_id_not_found(self):
        """Test getting task by non-existent ID raises error."""
        service = TodoService()

        service.add_task("Test task")

        with pytest.raises(ValueError, match="not found"):
            service.get_task_by_id(999)


class TestUpdateTask:
    """Tests for update_task operation."""

    def test_update_task_title(self):
        """Test updating task title."""
        service = TodoService()

        service.add_task("Old title")
        updated_task = service.update_task(1, title="New title")

        assert updated_task.title == "New title"
        assert updated_task.id == 1  # ID unchanged
        assert service.get_task_by_id(1).title == "New title"

    def test_update_task_description(self):
        """Test updating task description."""
        service = TodoService()

        service.add_task("Test task")
        updated_task = service.update_task(1, description="New description")

        assert updated_task.description == "New description"

    def test_update_task_priority(self):
        """Test updating task priority."""
        service = TodoService()

        service.add_task("Test task")
        updated_task = service.update_task(1, priority=Priority.HIGH)

        assert updated_task.priority == Priority.HIGH

    def test_update_task_tags(self):
        """Test updating task tags."""
        service = TodoService()

        service.add_task("Test task")
        updated_task = service.update_task(1, tags=["new", "tags"])

        assert updated_task.tags == ["new", "tags"]

    def test_update_task_multiple_fields(self):
        """Test updating multiple fields at once."""
        service = TodoService()

        service.add_task("Test task")
        updated_task = service.update_task(
            1,
            title="New title",
            description="New desc",
            priority=Priority.LOW
        )

        assert updated_task.title == "New title"
        assert updated_task.description == "New desc"
        assert updated_task.priority == Priority.LOW

    def test_update_task_invalid_id(self):
        """Test updating non-existent task raises error."""
        service = TodoService()

        with pytest.raises(ValueError, match="not found"):
            service.update_task(999, "New title")

    def test_update_task_invalid_title(self):
        """Test updating with invalid title raises error."""
        service = TodoService()

        service.add_task("Original title")

        with pytest.raises(ValueError, match="cannot be empty"):
            service.update_task(1, title="")


class TestDeleteTask:
    """Tests for delete_task operation."""

    def test_delete_task_valid(self):
        """Test deleting a task."""
        service = TodoService()

        service.add_task("Task 1")
        service.add_task("Task 2")

        deleted_task = service.delete_task(1)

        assert deleted_task.title == "Task 1"
        assert service.task_count() == 1

        # Verify remaining task is Task 2
        remaining = service.get_all_tasks()
        assert len(remaining) == 1
        assert remaining[0].title == "Task 2"

    def test_delete_task_non_reusable_id(self):
        """Test that deleted task IDs are not reused."""
        service = TodoService()

        # Add tasks 1, 2, 3
        service.add_task("Task 1")
        service.add_task("Task 2")
        service.add_task("Task 3")

        # Delete task 2
        service.delete_task(2)

        # Add new task - should get ID 4, not 2
        new_task = service.add_task("Task 4")

        assert new_task.id == 4
        assert service.task_count() == 3

    def test_delete_task_invalid_id(self):
        """Test deleting non-existent task raises error."""
        service = TodoService()

        with pytest.raises(ValueError, match="not found"):
            service.delete_task(999)


class TestMarkComplete:
    """Tests for mark_complete operation."""

    def test_mark_complete(self):
        """Test marking task as complete."""
        service = TodoService()

        service.add_task("Test task")
        updated_task, new_instance = service.mark_complete(1)

        assert updated_task.status == Status.COMPLETE
        assert updated_task.is_complete()
        assert new_instance is None  # Non-recurring task

    def test_mark_complete_already_complete(self):
        """Test marking already complete task raises error."""
        service = TodoService()

        service.add_task("Test task")
        service.mark_complete(1)

        with pytest.raises(ValueError, match="already complete"):
            service.mark_complete(1)

    def test_mark_complete_invalid_id(self):
        """Test marking non-existent task complete raises error."""
        service = TodoService()

        with pytest.raises(ValueError, match="not found"):
            service.mark_complete(999)


class TestMarkIncomplete:
    """Tests for mark_incomplete operation."""

    def test_mark_incomplete(self):
        """Test marking task as incomplete."""
        service = TodoService()

        service.add_task("Test task")
        service.mark_complete(1)
        updated_task = service.mark_incomplete(1)

        assert updated_task.status == Status.INCOMPLETE
        assert not updated_task.is_complete()

    def test_mark_incomplete_already_incomplete(self):
        """Test marking already incomplete task raises error."""
        service = TodoService()

        service.add_task("Test task")

        with pytest.raises(ValueError, match="already incomplete"):
            service.mark_incomplete(1)

    def test_mark_incomplete_invalid_id(self):
        """Test marking non-existent task incomplete raises error."""
        service = TodoService()

        with pytest.raises(ValueError, match="not found"):
            service.mark_incomplete(999)


class TestSearchTasks:
    """Tests for search_tasks operation."""

    def test_search_by_title(self):
        """Test searching by keyword in title."""
        service = TodoService()
        service.add_task("Buy groceries")
        service.add_task("Write report")
        service.add_task("Clean house")

        results = service.search_tasks("groceries")

        assert len(results) == 1
        assert results[0].title == "Buy groceries"

    def test_search_by_description(self):
        """Test searching by keyword in description."""
        service = TodoService()
        service.add_task("Task 1", description="Milk, eggs, bread")
        service.add_task("Task 2", description="Q4 summary")

        results = service.search_tasks("eggs")

        assert len(results) == 1
        assert results[0].title == "Task 1"

    def test_search_by_tag(self):
        """Test searching by keyword in tags."""
        service = TodoService()
        service.add_task("Task 1", tags=["home", "shopping"])
        service.add_task("Task 2", tags=["work", "urgent"])

        results = service.search_tasks("shopping")

        assert len(results) == 1
        assert results[0].title == "Task 1"

    def test_search_case_insensitive(self):
        """Test search is case-insensitive."""
        service = TodoService()
        service.add_task("Buy GROCERIES")

        results = service.search_tasks("groceries")

        assert len(results) == 1

    def test_search_no_matches(self):
        """Test search with no matching results."""
        service = TodoService()
        service.add_task("Task 1")
        service.add_task("Task 2")

        results = service.search_tasks("nonexistent")

        assert len(results) == 0

    def test_search_empty_keyword(self):
        """Test search with empty keyword returns all tasks."""
        service = TodoService()
        service.add_task("Task 1")
        service.add_task("Task 2")

        results = service.search_tasks("")

        assert len(results) == 2


class TestFilterTasks:
    """Tests for filter_tasks operation."""

    def test_filter_by_status_incomplete(self):
        """Test filtering by incomplete status."""
        service = TodoService()
        service.add_task("Task 1")  # incomplete
        service.add_task("Task 2")
        service.mark_complete(2)

        results = service.filter_tasks(status=Status.INCOMPLETE)

        assert len(results) == 1
        assert results[0].title == "Task 1"

    def test_filter_by_status_complete(self):
        """Test filtering by complete status."""
        service = TodoService()
        service.add_task("Task 1")
        service.add_task("Task 2")
        service.mark_complete(1)

        results = service.filter_tasks(status=Status.COMPLETE)

        assert len(results) == 1
        assert results[0].title == "Task 1"

    def test_filter_by_priority_high(self):
        """Test filtering by high priority."""
        service = TodoService()
        service.add_task("Task 1", priority=Priority.HIGH)
        service.add_task("Task 2", priority=Priority.LOW)
        service.add_task("Task 3", priority=Priority.HIGH)

        results = service.filter_tasks(priority=Priority.HIGH)

        assert len(results) == 2
        for task in results:
            assert task.priority == Priority.HIGH

    def test_filter_by_priority_medium(self):
        """Test filtering by medium priority."""
        service = TodoService()
        service.add_task("Task 1", priority=Priority.HIGH)
        service.add_task("Task 2", priority=Priority.MEDIUM)
        service.add_task("Task 3", priority=Priority.LOW)

        results = service.filter_tasks(priority=Priority.MEDIUM)

        assert len(results) == 1
        assert results[0].title == "Task 2"

    def test_filter_by_tag(self):
        """Test filtering by tag."""
        service = TodoService()
        service.add_task("Task 1", tags=["work", "urgent"])
        service.add_task("Task 2", tags=["home"])
        service.add_task("Task 3", tags=["work"])

        results = service.filter_tasks(tag="work")

        assert len(results) == 2
        for task in results:
            assert "work" in task.tags

    def test_filter_by_tag_case_insensitive(self):
        """Test tag filter is case-insensitive."""
        service = TodoService()
        service.add_task("Task 1", tags=["WORK"])

        results = service.filter_tasks(tag="work")

        assert len(results) == 1


class TestSortTasks:
    """Tests for sort_tasks operation."""

    def test_sort_alphabetical(self):
        """Test sorting alphabetically."""
        service = TodoService()
        service.add_task("Charlie task")
        service.add_task("Alpha task")
        service.add_task("Bravo task")

        results = service.sort_tasks("alphabetical")

        assert results[0].title == "Alpha task"
        assert results[1].title == "Bravo task"
        assert results[2].title == "Charlie task"

    def test_sort_alphabetical_case_insensitive(self):
        """Test alphabetical sort is case-insensitive."""
        service = TodoService()
        service.add_task("charlie")
        service.add_task("ALPHA")
        service.add_task("Bravo")

        results = service.sort_tasks("alphabetical")

        assert results[0].title == "ALPHA"
        assert results[1].title == "Bravo"
        assert results[2].title == "charlie"

    def test_sort_priority(self):
        """Test sorting by priority."""
        service = TodoService()
        service.add_task("Low task", priority=Priority.LOW)
        service.add_task("High task", priority=Priority.HIGH)
        service.add_task("Medium task", priority=Priority.MEDIUM)

        results = service.sort_tasks("priority")

        assert results[0].priority == Priority.HIGH
        assert results[1].priority == Priority.MEDIUM
        assert results[2].priority == Priority.LOW

    def test_sort_creation_order(self):
        """Test sorting by creation order."""
        service = TodoService()
        service.add_task("First task")
        service.add_task("Second task")
        service.add_task("Third task")

        results = service.sort_tasks("creation")

        assert results[0].title == "First task"
        assert results[1].title == "Second task"
        assert results[2].title == "Third task"


class TestGetDisplayTasks:
    """Tests for get_display_tasks with filter and sort."""

    def test_get_display_tasks_default(self):
        """Test get_display_tasks with no filter/sort."""
        service = TodoService()
        service.add_task("Task 1")
        service.add_task("Task 2")

        results = service.get_display_tasks()

        assert len(results) == 2

    def test_get_display_tasks_with_filter(self):
        """Test get_display_tasks applies filter."""
        service = TodoService()
        service.add_task("Task 1")
        service.add_task("Task 2")
        service.mark_complete(2)

        service.set_filter("status", Status.COMPLETE)
        results = service.get_display_tasks()

        assert len(results) == 1
        assert results[0].title == "Task 2"

    def test_get_display_tasks_with_sort(self):
        """Test get_display_tasks applies sort."""
        service = TodoService()
        service.add_task("Charlie")
        service.add_task("Alpha")
        service.add_task("Bravo")

        service.set_sort("alphabetical")
        results = service.get_display_tasks()

        assert results[0].title == "Alpha"
        assert results[1].title == "Bravo"
        assert results[2].title == "Charlie"


class TestTaskCount:
    """Tests for task_count helper."""

    def test_task_count_empty(self):
        """Test task count when no tasks exist."""
        service = TodoService()
        assert service.task_count() == 0

    def test_task_count_multiple(self):
        """Test task count with multiple tasks."""
        service = TodoService()

        service.add_task("Task 1")
        service.add_task("Task 2")
        service.add_task("Task 3")

        assert service.task_count() == 3

    def test_task_count_after_deletion(self):
        """Test task count updates after deletion."""
        service = TodoService()

        service.add_task("Task 1")
        service.add_task("Task 2")
        service.delete_task(1)

        assert service.task_count() == 1
