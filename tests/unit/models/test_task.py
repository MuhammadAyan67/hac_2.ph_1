"""
Unit tests for the Task model in the Todo Console Application.
"""
import pytest
from src.models.task import Task


def test_task_creation_with_valid_data():
    """Test creating a task with valid data."""
    task = Task(id=1, title="Test Task", description="Test Description", is_completed=False)
    
    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "Test Description"
    assert task.is_completed is False


def test_task_creation_with_minimal_data():
    """Test creating a task with minimal required data."""
    task = Task(id=1, title="Test Task")
    
    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == ""
    assert task.is_completed is False


def test_task_creation_with_empty_title_raises_error():
    """Test that creating a task with an empty title raises a ValueError."""
    with pytest.raises(ValueError, match="Task title cannot be empty"):
        Task(id=1, title="")


def test_task_creation_with_whitespace_only_title_raises_error():
    """Test that creating a task with a whitespace-only title raises a ValueError."""
    with pytest.raises(ValueError, match="Task title cannot be empty"):
        Task(id=1, title="   ")


def test_task_post_init_validation():
    """Test that the post-init validation works properly."""
    # Valid task should not raise an exception
    task = Task(id=1, title="Valid Task")
    assert task.title == "Valid Task"
    
    # Invalid task should raise an exception
    with pytest.raises(ValueError, match="Task title cannot be empty"):
        Task(id=2, title="")