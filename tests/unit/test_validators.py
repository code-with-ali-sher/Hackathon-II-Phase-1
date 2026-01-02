"""
Unit tests for validation utilities.

Tests validate_title, validate_priority, parse_tags functions.
"""
import pytest
from src.models.task import Priority, Status
from src.lib.validators import (
    validate_title,
    validate_priority,
    parse_tags,
    validate_description,
    validate_tags,
)


class TestValidateTitle:
    """Tests for validate_title function."""

    def test_valid_title(self):
        """Test valid title passes validation."""
        is_valid, error = validate_title("Buy groceries")
        assert is_valid is True
        assert error == ""

    def test_empty_title(self):
        """Test empty title fails validation."""
        is_valid, error = validate_title("")
        assert is_valid is False
        assert "cannot be empty" in error

    def test_whitespace_title(self):
        """Test whitespace-only title fails validation."""
        is_valid, error = validate_title("   \t\n  ")
        assert is_valid is False
        assert "cannot be empty" in error

    def test_title_too_long(self):
        """Test title >200 characters fails validation."""
        long_title = "a" * 201
        is_valid, error = validate_title(long_title)
        assert is_valid is False
        assert "200 characters or less" in error

    def test_title_max_length(self):
        """Test title with exactly 200 characters passes."""
        max_title = "a" * 200
        is_valid, error = validate_title(max_title)
        assert is_valid is True
        assert error == ""

    def test_title_with_unicode(self):
        """Test title with unicode characters passes."""
        is_valid, error = validate_title("Tarea en español 中文 日本語")
        assert is_valid is True
        assert error == ""


class TestValidatePriority:
    """Tests for validate_priority function."""

    def test_valid_high_priority(self):
        """Test High priority is valid."""
        is_valid, priority, error = validate_priority("High")
        assert is_valid is True
        assert priority == Priority.HIGH
        assert error == ""

    def test_valid_medium_priority(self):
        """Test Medium priority is valid."""
        is_valid, priority, error = validate_priority("Medium")
        assert is_valid is True
        assert priority == Priority.MEDIUM
        assert error == ""

    def test_valid_low_priority(self):
        """Test Low priority is valid."""
        is_valid, priority, error = validate_priority("Low")
        assert is_valid is True
        assert priority == Priority.LOW
        assert error == ""

    def test_case_insensitive_high(self):
        """Test priority is case-insensitive."""
        is_valid, priority, error = validate_priority("HIGH")
        assert is_valid is True
        assert priority == Priority.HIGH

    def test_case_insensitive_mixed(self):
        """Test mixed case priority."""
        is_valid, priority, error = validate_priority("mEdIuM")
        assert is_valid is True
        assert priority == Priority.MEDIUM

    def test_empty_priority_defaults_medium(self):
        """Test empty priority defaults to Medium."""
        is_valid, priority, error = validate_priority("")
        assert is_valid is True
        assert priority == Priority.MEDIUM
        assert error == ""

    def test_whitespace_priority_defaults_medium(self):
        """Test whitespace priority defaults to Medium."""
        is_valid, priority, error = validate_priority("   ")
        assert is_valid is True
        assert priority == Priority.MEDIUM

    def test_invalid_priority(self):
        """Test invalid priority fails."""
        is_valid, priority, error = validate_priority("Critical")
        assert is_valid is False
        assert priority is None
        assert "Invalid priority" in error

    def test_invalid_priority_number(self):
        """Test numeric priority fails."""
        is_valid, priority, error = validate_priority("1")
        assert is_valid is False
        assert priority is None


class TestParseTags:
    """Tests for parse_tags function."""

    def test_empty_input(self):
        """Test empty input returns empty list."""
        tags = parse_tags("")
        assert tags == []

    def test_whitespace_input(self):
        """Test whitespace input returns empty list."""
        tags = parse_tags("   ")
        assert tags == []

    def test_single_tag(self):
        """Test single tag parsing."""
        tags = parse_tags("work")
        assert tags == ["work"]

    def test_multiple_tags(self):
        """Test multiple comma-separated tags."""
        tags = parse_tags("work, home, shopping")
        assert tags == ["work", "home", "shopping"]

    def test_tags_with_whitespace(self):
        """Test tags with surrounding whitespace."""
        tags = parse_tags("  work  ,  home  ,  shopping  ")
        assert tags == ["work", "home", "shopping"]

    def test_tags_with_empty_parts(self):
        """Test tags with consecutive commas."""
        tags = parse_tags("work,,home")
        assert tags == ["work", "home"]

    def test_single_tag_with_comma(self):
        """Test single tag with trailing comma."""
        tags = parse_tags("work,")
        assert tags == ["work"]

    def test_tags_case_preserved(self):
        """Test tag case is preserved."""
        tags = parse_tags("Work, HOME, shopping")
        assert tags == ["Work", "HOME", "shopping"]


class TestValidateDescription:
    """Tests for validate_description function."""

    def test_valid_empty_description(self):
        """Test empty description is valid."""
        is_valid, error = validate_description("")
        assert is_valid is True
        assert error == ""

    def test_valid_short_description(self):
        """Test short description is valid."""
        is_valid, error = validate_description("Short desc")
        assert is_valid is True
        assert error == ""

    def test_description_max_length(self):
        """Test description with exactly 500 chars is valid."""
        desc = "a" * 500
        is_valid, error = validate_description(desc)
        assert is_valid is True
        assert error == ""

    def test_description_too_long(self):
        """Test description >500 characters fails."""
        desc = "a" * 501
        is_valid, error = validate_description(desc)
        assert is_valid is False
        assert "500 characters or less" in error


class TestValidateTags:
    """Tests for validate_tags function."""

    def test_valid_empty_tags(self):
        """Test empty tags list is valid."""
        is_valid, error = validate_tags([])
        assert is_valid is True
        assert error == ""

    def test_valid_single_tag(self):
        """Test single valid tag."""
        is_valid, error = validate_tags(["work"])
        assert is_valid is True
        assert error == ""

    def test_valid_multiple_tags(self):
        """Test multiple valid tags."""
        is_valid, error = validate_tags(["work", "home", "shopping"])
        assert is_valid is True
        assert error == ""

    def test_tag_too_long(self):
        """Test tag >50 characters fails."""
        is_valid, error = validate_tags(["a" * 51])
        assert is_valid is False
        assert "50 characters or less" in error

    def test_tag_max_length(self):
        """Test tag with exactly 50 chars is valid."""
        is_valid, error = validate_tags(["a" * 50])
        assert is_valid is True
        assert error == ""

    def test_empty_tag_in_list(self):
        """Test empty string in tags list fails."""
        is_valid, error = validate_tags(["work", "", "home"])
        assert is_valid is False
        assert "cannot be empty" in error

    def test_whitespace_tag_in_list(self):
        """Test whitespace-only tag in list fails."""
        is_valid, error = validate_tags(["work", "   ", "home"])
        assert is_valid is False
        assert "cannot be empty" in error
