"""
Integration test for marking tasks complete in the Todo Console Application.
"""
import pytest
from src.services.task_manager import TaskManager
from src.cli.console_app import ConsoleApp


def test_mark_task_complete_integration():
    """Test the complete flow of marking a task as complete through the console interface."""
    # Initialize components
    task_manager = TaskManager()
    console_app = ConsoleApp(task_manager)
    
    # Add a task
    task_id = task_manager.create_task("Test Task", "Test Description")
    
    # Verify it's initially incomplete
    initial_task = task_manager.get_task(task_id)
    assert initial_task.is_completed is False
    
    # Mark as complete using the task manager
    success = task_manager.mark_task_complete(task_id)
    
    # Verify the operation was successful
    assert success is True
    
    # Verify the task is now complete
    completed_task = task_manager.get_task(task_id)
    assert completed_task.is_completed is True
    assert completed_task.title == "Test Task"
    assert completed_task.description == "Test Description"
    
    # Verify the change is reflected when getting all tasks
    all_tasks = task_manager.get_all_tasks()
    task_from_list = next((t for t in all_tasks if t['id'] == task_id), None)
    assert task_from_list is not None
    assert task_from_list['is_completed'] is True


def test_mark_multiple_tasks_complete_integration():
    """Test marking multiple tasks as complete."""
    # Initialize components
    task_manager = TaskManager()
    console_app = ConsoleApp(task_manager)
    
    # Add multiple tasks
    id1 = task_manager.create_task("Task 1", "Description 1")
    id2 = task_manager.create_task("Task 2", "Description 2")
    id3 = task_manager.create_task("Task 3", "Description 3")
    
    # Verify they're initially incomplete
    all_tasks = task_manager.get_all_tasks()
    for task in all_tasks:
        assert task['is_completed'] is False
    
    # Mark them as complete
    task_manager.mark_task_complete(id1)
    task_manager.mark_task_complete(id2)
    task_manager.mark_task_complete(id3)
    
    # Verify they're now complete
    all_tasks = task_manager.get_all_tasks()
    task_dict = {task['id']: task for task in all_tasks}
    
    assert task_dict[id1]['is_completed'] is True
    assert task_dict[id2]['is_completed'] is True
    assert task_dict[id3]['is_completed'] is True
    
    # Verify other properties remain unchanged
    assert task_dict[id1]['title'] == "Task 1"
    assert task_dict[id2]['title'] == "Task 2"
    assert task_dict[id3]['title'] == "Task 3"


def test_mark_task_complete_then_view_tasks():
    """Test marking a task as complete and then viewing all tasks."""
    # Initialize components
    task_manager = TaskManager()
    console_app = ConsoleApp(task_manager)
    
    # Add tasks
    id1 = task_manager.create_task("Task 1", "Description 1")
    id2 = task_manager.create_task("Task 2", "Description 2")
    id3 = task_manager.create_task("Task 3", "Description 3")
    
    # Mark one task as complete
    task_manager.mark_task_complete(id2)
    
    # Get all tasks and verify the completion status
    all_tasks = task_manager.get_all_tasks()
    
    task_dict = {task['id']: task for task in all_tasks}
    
    # Task 1 should be incomplete
    assert task_dict[id1]['is_completed'] is False
    
    # Task 2 should be complete
    assert task_dict[id2]['is_completed'] is True
    
    # Task 3 should be incomplete
    assert task_dict[id3]['is_completed'] is False


def test_mark_task_complete_preserves_other_attributes():
    """Test that marking a task as complete preserves all other attributes."""
    # Initialize components
    task_manager = TaskManager()
    console_app = ConsoleApp(task_manager)
    
    # Add a task with specific attributes
    task_id = task_manager.create_task("Original Title", "Original Description")
    
    # Store original attributes
    original_task = task_manager.get_task(task_id)
    original_id = original_task.id
    original_title = original_task.title
    original_description = original_task.description
    
    # Mark as complete
    task_manager.mark_task_complete(task_id)
    
    # Verify all attributes are preserved except completion status
    updated_task = task_manager.get_task(task_id)
    assert updated_task.id == original_id
    assert updated_task.title == original_title
    assert updated_task.description == original_description
    assert updated_task.is_completed is True  # Only this should change


def test_mark_task_complete_then_update_task():
    """Test marking a task as complete, then updating it."""
    # Initialize components
    task_manager = TaskManager()
    console_app = ConsoleApp(task_manager)
    
    # Add a task
    task_id = task_manager.create_task("Original Title", "Original Description")
    
    # Mark as complete
    task_manager.mark_task_complete(task_id)
    
    # Verify it's complete
    task = task_manager.get_task(task_id)
    assert task.is_completed is True
    
    # Update the task
    task_manager.update_task(task_id, "Updated Title", "Updated Description")
    
    # Verify it's still complete after update
    updated_task = task_manager.get_task(task_id)
    assert updated_task.is_completed is True
    assert updated_task.title == "Updated Title"
    assert updated_task.description == "Updated Description"