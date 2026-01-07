"""
Unit tests for the TaskManager mark_task_complete method in the Todo Console Application.
"""
import pytest
from src.services.task_manager import TaskManager


def test_mark_task_complete_success():
    """Test successfully marking a task as complete."""
    task_manager = TaskManager()
    
    # Create a task
    task_id = task_manager.create_task("Test Task", "Test Description")
    
    # Verify it's initially incomplete
    initial_task = task_manager.get_task(task_id)
    assert initial_task.is_completed is False
    
    # Mark as complete
    result = task_manager.mark_task_complete(task_id)
    
    # Verify the operation was successful
    assert result is True
    
    # Verify the task is now complete
    updated_task = task_manager.get_task(task_id)
    assert updated_task.is_completed is True
    # Verify other properties remain unchanged
    assert updated_task.title == "Test Task"
    assert updated_task.description == "Test Description"


def test_mark_task_complete_nonexistent_task_raises_error():
    """Test that marking a non-existent task as complete raises a KeyError."""
    task_manager = TaskManager()
    
    # Try to mark a task that doesn't exist
    with pytest.raises(KeyError, match="Task with ID 999 does not exist"):
        task_manager.mark_task_complete(999)


def test_mark_task_complete_already_complete():
    """Test marking a task that's already complete."""
    task_manager = TaskManager()
    
    # Create a task and mark it as complete
    task_id = task_manager.create_task("Test Task", "Test Description")
    task_manager.mark_task_complete(task_id)
    
    # Verify it's complete
    task = task_manager.get_task(task_id)
    assert task.is_completed is True
    
    # Try to mark it as complete again
    result = task_manager.mark_task_complete(task_id)
    
    # Verify the operation was successful
    assert result is True
    
    # Verify it's still complete
    task = task_manager.get_task(task_id)
    assert task.is_completed is True


def test_mark_multiple_tasks_complete():
    """Test marking multiple tasks as complete."""
    task_manager = TaskManager()
    
    # Create multiple tasks
    id1 = task_manager.create_task("Task 1", "Description 1")
    id2 = task_manager.create_task("Task 2", "Description 2")
    id3 = task_manager.create_task("Task 3", "Description 3")
    
    # Verify they're initially incomplete
    task1 = task_manager.get_task(id1)
    task2 = task_manager.get_task(id2)
    task3 = task_manager.get_task(id3)
    assert not task1.is_completed
    assert not task2.is_completed
    assert not task3.is_completed
    
    # Mark them as complete
    result1 = task_manager.mark_task_complete(id1)
    result2 = task_manager.mark_task_complete(id2)
    result3 = task_manager.mark_task_complete(id3)
    
    # Verify all operations were successful
    assert result1 is True
    assert result2 is True
    assert result3 is True
    
    # Verify they're now complete
    task1 = task_manager.get_task(id1)
    task2 = task_manager.get_task(id2)
    task3 = task_manager.get_task(id3)
    assert task1.is_completed is True
    assert task2.is_completed is True
    assert task3.is_completed is True


def test_mark_task_complete_then_get_all_tasks():
    """Test that marked tasks appear as complete when getting all tasks."""
    task_manager = TaskManager()
    
    # Create a task
    task_id = task_manager.create_task("Test Task", "Test Description")
    
    # Verify it appears as incomplete in the list
    all_tasks = task_manager.get_all_tasks()
    incomplete_task = next((t for t in all_tasks if t['id'] == task_id), None)
    assert incomplete_task is not None
    assert incomplete_task['is_completed'] is False
    
    # Mark as complete
    task_manager.mark_task_complete(task_id)
    
    # Verify it appears as complete in the list
    all_tasks = task_manager.get_all_tasks()
    complete_task = next((t for t in all_tasks if t['id'] == task_id), None)
    assert complete_task is not None
    assert complete_task['is_completed'] is True


def test_mark_task_complete_preserves_other_properties():
    """Test that marking a task as complete preserves all other properties."""
    task_manager = TaskManager()
    
    # Create a task with specific properties
    task_id = task_manager.create_task("Original Title", "Original Description")
    
    # Store original properties
    original_task = task_manager.get_task(task_id)
    original_id = original_task.id
    original_title = original_task.title
    original_description = original_task.description
    
    # Mark as complete
    task_manager.mark_task_complete(task_id)
    
    # Verify all properties are preserved except completion status
    updated_task = task_manager.get_task(task_id)
    assert updated_task.id == original_id
    assert updated_task.title == original_title
    assert updated_task.description == original_description
    assert updated_task.is_completed is True  # Only this should change