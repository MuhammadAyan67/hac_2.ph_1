"""
Unit tests for the TaskManager service in the Todo Console Application.
"""
import pytest
from src.services.task_manager import TaskManager
from src.models.task import Task


def test_create_task_with_valid_data():
    """Test creating a task with valid title and description."""
    task_manager = TaskManager()
    
    task_id = task_manager.create_task("Test Task", "Test Description")
    
    # Verify the returned ID is 1 (first task)
    assert task_id == 1
    
    # Verify the task was stored correctly
    task = task_manager.get_task(task_id)
    assert task.id == task_id
    assert task.title == "Test Task"
    assert task.description == "Test Description"
    assert task.is_completed is False


def test_create_task_with_title_only():
    """Test creating a task with only a title."""
    task_manager = TaskManager()
    
    task_id = task_manager.create_task("Test Task")
    
    # Verify the returned ID is 1 (first task)
    assert task_id == 1
    
    # Verify the task was stored correctly with empty description
    task = task_manager.get_task(task_id)
    assert task.id == task_id
    assert task.title == "Test Task"
    assert task.description == ""
    assert task.is_completed is False


def test_create_task_with_empty_title_raises_error():
    """Test that creating a task with an empty title raises a ValueError."""
    task_manager = TaskManager()
    
    with pytest.raises(ValueError, match="Task title cannot be empty"):
        task_manager.create_task("")


def test_create_task_with_whitespace_only_title_raises_error():
    """Test that creating a task with a whitespace-only title raises a ValueError."""
    task_manager = TaskManager()
    
    with pytest.raises(ValueError, match="Task title cannot be empty"):
        task_manager.create_task("   ")


def test_create_multiple_tasks_gets_unique_ids():
    """Test that multiple tasks get unique, sequential IDs."""
    task_manager = TaskManager()
    
    id1 = task_manager.create_task("First Task")
    id2 = task_manager.create_task("Second Task")
    id3 = task_manager.create_task("Third Task")
    
    assert id1 == 1
    assert id2 == 2
    assert id3 == 3


def test_create_task_auto_assigns_id():
    """Test that task IDs are automatically assigned."""
    task_manager = TaskManager()
    
    task_id = task_manager.create_task("Test Task")
    
    # First task should get ID 1
    assert task_id == 1
    
    # Verify the task exists in storage
    assert task_manager.get_task(task_id) is not None


def test_create_task_defaults_to_incomplete():
    """Test that created tasks are marked as incomplete by default."""
    task_manager = TaskManager()
    
    task_id = task_manager.create_task("Test Task")
    task = task_manager.get_task(task_id)
    
    assert task.is_completed is False