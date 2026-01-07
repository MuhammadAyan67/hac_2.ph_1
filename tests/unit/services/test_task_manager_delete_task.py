"""
Unit tests for the TaskManager delete_task method in the Todo Console Application.
"""
import pytest
from src.services.task_manager import TaskManager


def test_delete_task_success():
    """Test successfully deleting a task."""
    task_manager = TaskManager()
    
    # Create a task
    task_id = task_manager.create_task("Test Task", "Test Description")
    
    # Verify the task exists
    assert task_manager.get_task(task_id) is not None
    
    # Delete the task
    result = task_manager.delete_task(task_id)
    
    # Verify the operation was successful
    assert result is True
    
    # Verify the task no longer exists
    with pytest.raises(KeyError):
        task_manager.get_task(task_id)


def test_delete_nonexistent_task_raises_error():
    """Test that deleting a non-existent task raises a KeyError."""
    task_manager = TaskManager()
    
    # Try to delete a task that doesn't exist
    with pytest.raises(KeyError, match="Task with ID 999 does not exist"):
        task_manager.delete_task(999)


def test_delete_task_then_get_all_tasks():
    """Test that deleted tasks no longer appear in get_all_tasks."""
    task_manager = TaskManager()
    
    # Create multiple tasks
    id1 = task_manager.create_task("Task 1", "Description 1")
    id2 = task_manager.create_task("Task 2", "Description 2")
    id3 = task_manager.create_task("Task 3", "Description 3")
    
    # Verify all tasks exist
    all_tasks = task_manager.get_all_tasks()
    assert len(all_tasks) == 3
    
    # Delete one task
    task_manager.delete_task(id2)
    
    # Verify the deleted task no longer appears
    all_tasks = task_manager.get_all_tasks()
    assert len(all_tasks) == 2
    
    # Verify the correct task was deleted
    task_ids = [task['id'] for task in all_tasks]
    assert id1 in task_ids
    assert id3 in task_ids
    assert id2 not in task_ids


def test_delete_all_tasks():
    """Test deleting all tasks."""
    task_manager = TaskManager()
    
    # Create multiple tasks
    id1 = task_manager.create_task("Task 1", "Description 1")
    id2 = task_manager.create_task("Task 2", "Description 2")
    id3 = task_manager.create_task("Task 3", "Description 3")
    
    # Verify all tasks exist
    all_tasks = task_manager.get_all_tasks()
    assert len(all_tasks) == 3
    
    # Delete all tasks
    task_manager.delete_task(id1)
    task_manager.delete_task(id2)
    task_manager.delete_task(id3)
    
    # Verify no tasks remain
    all_tasks = task_manager.get_all_tasks()
    assert len(all_tasks) == 0


def test_delete_task_that_was_marked_complete():
    """Test deleting a task that was marked as complete."""
    task_manager = TaskManager()
    
    # Create a task and mark it as complete
    task_id = task_manager.create_task("Test Task", "Test Description")
    task_manager.mark_task_complete(task_id)
    
    # Verify the task is complete
    task = task_manager.get_task(task_id)
    assert task.is_completed is True
    
    # Delete the task
    result = task_manager.delete_task(task_id)
    
    # Verify the operation was successful
    assert result is True
    
    # Verify the task no longer exists
    with pytest.raises(KeyError):
        task_manager.get_task(task_id)


def test_delete_task_then_try_to_update():
    """Test that updating a deleted task raises an error."""
    task_manager = TaskManager()
    
    # Create a task
    task_id = task_manager.create_task("Test Task", "Test Description")
    
    # Delete the task
    task_manager.delete_task(task_id)
    
    # Try to update the deleted task
    with pytest.raises(KeyError):
        task_manager.update_task(task_id, "New Title")


def test_delete_task_then_try_to_mark_complete():
    """Test that marking a deleted task as complete raises an error."""
    task_manager = TaskManager()
    
    # Create a task
    task_id = task_manager.create_task("Test Task", "Test Description")
    
    # Delete the task
    task_manager.delete_task(task_id)
    
    # Try to mark the deleted task as complete
    with pytest.raises(KeyError):
        task_manager.mark_task_complete(task_id)


def test_delete_middle_task_in_sequence():
    """Test deleting a task from the middle of the sequence."""
    task_manager = TaskManager()
    
    # Create tasks (this will assign IDs 1, 2, 3)
    id1 = task_manager.create_task("Task 1", "Description 1")
    id2 = task_manager.create_task("Task 2", "Description 2")
    id3 = task_manager.create_task("Task 3", "Description 3")
    
    # Verify all exist
    assert task_manager.get_task(id1) is not None
    assert task_manager.get_task(id2) is not None
    assert task_manager.get_task(id3) is not None
    
    # Delete the middle task
    task_manager.delete_task(id2)
    
    # Verify the others still exist
    assert task_manager.get_task(id1) is not None
    assert task_manager.get_task(id3) is not None
    
    # Verify the deleted one no longer exists
    with pytest.raises(KeyError):
        task_manager.get_task(id2)