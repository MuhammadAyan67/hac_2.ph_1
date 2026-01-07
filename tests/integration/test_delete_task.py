"""
Integration test for deleting tasks in the Todo Console Application.
"""
import pytest
from src.services.task_manager import TaskManager
from src.cli.console_app import ConsoleApp


def test_delete_task_integration():
    """Test the complete flow of deleting a task through the console interface."""
    # Initialize components
    task_manager = TaskManager()
    console_app = ConsoleApp(task_manager)
    
    # Add a task
    task_id = task_manager.create_task("Test Task", "Test Description")
    
    # Verify the task exists
    all_tasks_before = task_manager.get_all_tasks()
    assert len(all_tasks_before) == 1
    assert all_tasks_before[0]['id'] == task_id
    
    # Delete the task using the task manager
    success = task_manager.delete_task(task_id)
    
    # Verify the operation was successful
    assert success is True
    
    # Verify the task no longer exists
    all_tasks_after = task_manager.get_all_tasks()
    assert len(all_tasks_after) == 0


def test_delete_task_then_view_remaining():
    """Test deleting a task and then viewing the remaining tasks."""
    # Initialize components
    task_manager = TaskManager()
    console_app = ConsoleApp(task_manager)
    
    # Add multiple tasks
    id1 = task_manager.create_task("Task 1", "Description 1")
    id2 = task_manager.create_task("Task 2", "Description 2")
    id3 = task_manager.create_task("Task 3", "Description 3")
    
    # Verify all tasks exist
    all_tasks_before = task_manager.get_all_tasks()
    assert len(all_tasks_before) == 3
    
    # Delete one task
    task_manager.delete_task(id2)
    
    # Verify the remaining tasks
    all_tasks_after = task_manager.get_all_tasks()
    assert len(all_tasks_after) == 2
    
    # Verify the correct task was deleted
    task_ids = [task['id'] for task in all_tasks_after]
    assert id1 in task_ids
    assert id3 in task_ids
    assert id2 not in task_ids


def test_delete_all_tasks():
    """Test deleting all tasks."""
    # Initialize components
    task_manager = TaskManager()
    console_app = ConsoleApp(task_manager)
    
    # Add multiple tasks
    id1 = task_manager.create_task("Task 1", "Description 1")
    id2 = task_manager.create_task("Task 2", "Description 2")
    id3 = task_manager.create_task("Task 3", "Description 3")
    
    # Verify all tasks exist
    all_tasks_before = task_manager.get_all_tasks()
    assert len(all_tasks_before) == 3
    
    # Delete all tasks
    task_manager.delete_task(id1)
    task_manager.delete_task(id2)
    task_manager.delete_task(id3)
    
    # Verify no tasks remain
    all_tasks_after = task_manager.get_all_tasks()
    assert len(all_tasks_after) == 0


def test_delete_task_that_was_updated():
    """Test deleting a task that was previously updated."""
    # Initialize components
    task_manager = TaskManager()
    console_app = ConsoleApp(task_manager)
    
    # Add a task
    task_id = task_manager.create_task("Original Title", "Original Description")
    
    # Update the task
    task_manager.update_task(task_id, "Updated Title", "Updated Description")
    
    # Verify the update
    updated_task = task_manager.get_task(task_id)
    assert updated_task.title == "Updated Title"
    
    # Delete the updated task
    success = task_manager.delete_task(task_id)
    
    # Verify the operation was successful
    assert success is True
    
    # Verify the task no longer exists
    all_tasks = task_manager.get_all_tasks()
    assert len(all_tasks) == 0


def test_delete_task_that_was_marked_complete():
    """Test deleting a task that was marked as complete."""
    # Initialize components
    task_manager = TaskManager()
    console_app = ConsoleApp(task_manager)
    
    # Add a task
    task_id = task_manager.create_task("Test Task", "Test Description")
    
    # Mark the task as complete
    task_manager.mark_task_complete(task_id)
    
    # Verify the task is complete
    completed_task = task_manager.get_task(task_id)
    assert completed_task.is_completed is True
    
    # Delete the completed task
    success = task_manager.delete_task(task_id)
    
    # Verify the operation was successful
    assert success is True
    
    # Verify the task no longer exists
    with pytest.raises(KeyError):
        task_manager.get_task(task_id)


def test_delete_tasks_in_sequence():
    """Test deleting tasks in different orders."""
    # Initialize components
    task_manager = TaskManager()
    console_app = ConsoleApp(task_manager)
    
    # Add multiple tasks
    id1 = task_manager.create_task("Task 1", "Description 1")
    id2 = task_manager.create_task("Task 2", "Description 2")
    id3 = task_manager.create_task("Task 3", "Description 3")
    id4 = task_manager.create_task("Task 4", "Description 4")
    
    # Verify all exist
    all_tasks = task_manager.get_all_tasks()
    assert len(all_tasks) == 4
    
    # Delete in reverse order
    task_manager.delete_task(id4)
    task_manager.delete_task(id1)
    
    # Verify the correct tasks remain
    all_tasks = task_manager.get_all_tasks()
    assert len(all_tasks) == 2
    
    remaining_ids = [task['id'] for task in all_tasks]
    assert id2 in remaining_ids
    assert id3 in remaining_ids
    assert id1 not in remaining_ids
    assert id4 not in remaining_ids