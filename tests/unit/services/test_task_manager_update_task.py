"""
Unit tests for the TaskManager update_task method in the Todo Console Application.
"""
import pytest
from src.services.task_manager import TaskManager


def test_update_task_title():
    """Test updating the title of an existing task."""
    task_manager = TaskManager()
    
    # Create a task
    task_id = task_manager.create_task("Original Title", "Original Description")
    
    # Update the title
    result = task_manager.update_task(task_id, "New Title")
    
    # Verify the update was successful
    assert result is True
    
    # Verify the task has the new title
    updated_task = task_manager.get_task(task_id)
    assert updated_task.title == "New Title"
    assert updated_task.description == "Original Description"  # Should remain unchanged


def test_update_task_description():
    """Test updating the description of an existing task."""
    task_manager = TaskManager()
    
    # Create a task
    task_id = task_manager.create_task("Original Title", "Original Description")
    
    # Update the description
    result = task_manager.update_task(task_id, description="New Description")
    
    # Verify the update was successful
    assert result is True
    
    # Verify the task has the new description
    updated_task = task_manager.get_task(task_id)
    assert updated_task.title == "Original Title"  # Should remain unchanged
    assert updated_task.description == "New Description"


def test_update_task_both_title_and_description():
    """Test updating both title and description of an existing task."""
    task_manager = TaskManager()
    
    # Create a task
    task_id = task_manager.create_task("Original Title", "Original Description")
    
    # Update both title and description
    result = task_manager.update_task(task_id, "New Title", "New Description")
    
    # Verify the update was successful
    assert result is True
    
    # Verify the task has the new title and description
    updated_task = task_manager.get_task(task_id)
    assert updated_task.title == "New Title"
    assert updated_task.description == "New Description"


def test_update_task_nonexistent_task_raises_error():
    """Test that updating a non-existent task raises a KeyError."""
    task_manager = TaskManager()
    
    # Try to update a task that doesn't exist
    with pytest.raises(KeyError, match="Task with ID 999 does not exist"):
        task_manager.update_task(999, "New Title")


def test_update_task_with_empty_title_raises_error():
    """Test that updating a task with an empty title raises a ValueError."""
    task_manager = TaskManager()
    
    # Create a task
    task_id = task_manager.create_task("Original Title", "Original Description")
    
    # Try to update with an empty title
    with pytest.raises(ValueError, match="Task title cannot be empty"):
        task_manager.update_task(task_id, "")


def test_update_task_with_whitespace_only_title_raises_error():
    """Test that updating a task with a whitespace-only title raises a ValueError."""
    task_manager = TaskManager()
    
    # Create a task
    task_id = task_manager.create_task("Original Title", "Original Description")
    
    # Try to update with a whitespace-only title
    with pytest.raises(ValueError, match="Task title cannot be empty"):
        task_manager.update_task(task_id, "   ")


def test_update_task_with_none_values_keeps_original():
    """Test that passing None for title or description keeps the original values."""
    task_manager = TaskManager()
    
    # Create a task
    task_id = task_manager.create_task("Original Title", "Original Description")
    
    # Update with None values (should keep originals)
    result = task_manager.update_task(task_id, title=None, description=None)
    
    # Verify the update was successful
    assert result is True
    
    # Verify the task still has the original values
    updated_task = task_manager.get_task(task_id)
    assert updated_task.title == "Original Title"
    assert updated_task.description == "Original Description"


def test_update_task_partial_updates():
    """Test that partial updates work correctly."""
    task_manager = TaskManager()
    
    # Create a task
    task_id = task_manager.create_task("Original Title", "Original Description")
    
    # Update only the title
    task_manager.update_task(task_id, title="New Title")
    
    # Verify only the title changed
    updated_task = task_manager.get_task(task_id)
    assert updated_task.title == "New Title"
    assert updated_task.description == "Original Description"
    
    # Update only the description
    task_manager.update_task(task_id, description="New Description")
    
    # Verify only the description changed (title stays new)
    updated_task = task_manager.get_task(task_id)
    assert updated_task.title == "New Title"
    assert updated_task.description == "New Description"


def test_update_task_completion_status_not_changed():
    """Test that updating a task doesn't change its completion status."""
    task_manager = TaskManager()
    
    # Create a task and mark it as complete
    task_id = task_manager.create_task("Original Title", "Original Description")
    task_manager.mark_task_complete(task_id)
    
    # Verify it's complete
    original_task = task_manager.get_task(task_id)
    assert original_task.is_completed is True
    
    # Update the task
    task_manager.update_task(task_id, "New Title", "New Description")
    
    # Verify it's still complete after update
    updated_task = task_manager.get_task(task_id)
    assert updated_task.is_completed is True
    assert updated_task.title == "New Title"
    assert updated_task.description == "New Description"