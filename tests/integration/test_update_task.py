"""
Integration test for updating tasks in the Todo Console Application.
"""
import pytest
from src.services.task_manager import TaskManager
from src.cli.console_app import ConsoleApp


def test_update_task_integration():
    """Test the complete flow of updating a task through the console interface."""
    # Initialize components
    task_manager = TaskManager()
    console_app = ConsoleApp(task_manager)
    
    # Add a task
    original_id = task_manager.create_task("Original Title", "Original Description")
    
    # Update the task using the task manager
    success = task_manager.update_task(original_id, "Updated Title", "Updated Description")
    
    # Verify the update was successful
    assert success is True
    
    # Verify the task has the updated values
    updated_task = task_manager.get_task(original_id)
    assert updated_task.title == "Updated Title"
    assert updated_task.description == "Updated Description"
    
    # Verify the task appears with updated values in the list
    all_tasks = task_manager.get_all_tasks()
    updated_task_from_list = next((t for t in all_tasks if t['id'] == original_id), None)
    assert updated_task_from_list is not None
    assert updated_task_from_list['title'] == "Updated Title"
    assert updated_task_from_list['description'] == "Updated Description"


def test_update_task_title_only():
    """Test updating only the title of a task."""
    # Initialize components
    task_manager = TaskManager()
    console_app = ConsoleApp(task_manager)
    
    # Add a task
    task_id = task_manager.create_task("Original Title", "Original Description")
    
    # Update only the title
    success = task_manager.update_task(task_id, title="Updated Title")
    
    # Verify the update was successful
    assert success is True
    
    # Verify only the title changed
    updated_task = task_manager.get_task(task_id)
    assert updated_task.title == "Updated Title"
    assert updated_task.description == "Original Description"  # Should remain unchanged


def test_update_task_description_only():
    """Test updating only the description of a task."""
    # Initialize components
    task_manager = TaskManager()
    console_app = ConsoleApp(task_manager)
    
    # Add a task
    task_id = task_manager.create_task("Original Title", "Original Description")
    
    # Update only the description
    success = task_manager.update_task(task_id, description="Updated Description")
    
    # Verify the update was successful
    assert success is True
    
    # Verify only the description changed
    updated_task = task_manager.get_task(task_id)
    assert updated_task.title == "Original Title"  # Should remain unchanged
    assert updated_task.description == "Updated Description"


def test_update_task_preserves_completion_status():
    """Test that updating a task preserves its completion status."""
    # Initialize components
    task_manager = TaskManager()
    console_app = ConsoleApp(task_manager)
    
    # Add a task and mark it as complete
    task_id = task_manager.create_task("Original Title", "Original Description")
    task_manager.mark_task_complete(task_id)
    
    # Verify it's complete before update
    original_task = task_manager.get_task(task_id)
    assert original_task.is_completed is True
    
    # Update the task
    task_manager.update_task(task_id, "Updated Title", "Updated Description")
    
    # Verify it's still complete after update
    updated_task = task_manager.get_task(task_id)
    assert updated_task.is_completed is True
    assert updated_task.title == "Updated Title"
    assert updated_task.description == "Updated Description"


def test_update_multiple_tasks():
    """Test updating multiple tasks."""
    # Initialize components
    task_manager = TaskManager()
    console_app = ConsoleApp(task_manager)
    
    # Add multiple tasks
    id1 = task_manager.create_task("Task 1", "Description 1")
    id2 = task_manager.create_task("Task 2", "Description 2")
    id3 = task_manager.create_task("Task 3", "Description 3")
    
    # Update each task
    task_manager.update_task(id1, "Updated Task 1", "Updated Description 1")
    task_manager.update_task(id2, "Updated Task 2")
    task_manager.update_task(id3, description="Updated Description 3")
    
    # Verify all updates
    task1 = task_manager.get_task(id1)
    assert task1.title == "Updated Task 1"
    assert task1.description == "Updated Description 1"
    
    task2 = task_manager.get_task(id2)
    assert task2.title == "Updated Task 2"
    assert task2.description == "Description 2"  # Original description preserved
    
    task3 = task_manager.get_task(id3)
    assert task3.title == "Task 3"  # Original title preserved
    assert task3.description == "Updated Description 3"


def test_update_task_then_view():
    """Test updating a task and then viewing all tasks."""
    # Initialize components
    task_manager = TaskManager()
    console_app = ConsoleApp(task_manager)
    
    # Add tasks
    id1 = task_manager.create_task("Task 1", "Description 1")
    id2 = task_manager.create_task("Task 2", "Description 2")
    
    # Update one task
    task_manager.update_task(id1, "Updated Task 1", "Updated Description 1")
    
    # Get all tasks and verify the update is reflected
    all_tasks = task_manager.get_all_tasks()
    updated_task = next((t for t in all_tasks if t['id'] == id1), None)
    
    assert updated_task is not None
    assert updated_task['title'] == "Updated Task 1"
    assert updated_task['description'] == "Updated Description 1"
    
    # Verify the other task wasn't affected
    other_task = next((t for t in all_tasks if t['id'] == id2), None)
    assert other_task is not None
    assert other_task['title'] == "Task 2"
    assert other_task['description'] == "Description 2"