# tests/conftest.py
"""Pytest fixtures for the Todo List application tests."""

import pytest
from datetime import datetime
from typing import List


@pytest.fixture
def sample_task_data():
    """Sample task data dictionary for testing."""
    return {
        "title": "Test Task",
        "description": "Test description",
        "priority": "Medium",
        "tags": ["test", "sample"],
    }


@pytest.fixture
def sample_tasks_data():
    """List of sample task data dictionaries for testing."""
    return [
        {
            "title": "First Task",
            "description": "Description one",
            "priority": "High",
            "tags": ["work"],
        },
        {
            "title": "Second Task",
            "description": "Description two",
            "priority": "Low",
            "tags": ["personal", "home"],
        },
        {
            "title": "Third Task",
            "description": "Description three",
            "priority": "Medium",
            "tags": ["work", "urgent"],
        },
    ]


@pytest.fixture
def task_title():
    """Valid task title for testing."""
    return "Buy groceries"


@pytest.fixture
def task_description():
    """Valid task description for testing."""
    return "Milk, eggs, bread"


@pytest.fixture
def task_tags():
    """Valid task tags for testing."""
    return "home, shopping"


@pytest.fixture
def empty_priority():
    """Empty priority value (should default to Medium)."""
    return ""


@pytest.fixture
def empty_tags():
    """Empty tags value (should result in empty list)."""
    return ""


@pytest.fixture
def long_title():
    """Title exceeding 200 characters for validation testing."""
    return "A" * 201


@pytest.fixture
def whitespace_title():
    """Title that is only whitespace for validation testing."""
    return "   \t\n  "


@pytest.fixture
def mock_datetime(monkeypatch):
    """Mock datetime.now() for consistent timestamp testing."""
    fixed_time = datetime(2025, 12, 31, 14, 30, 0)

    class MockDatetime:
        @classmethod
        def now(cls):
            return fixed_time

    monkeypatch.setattr("datetime", MockDatetime)
    return fixed_time
