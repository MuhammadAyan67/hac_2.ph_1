"""
Unit tests for the TaskManager get_all_tasks method in the Todo Console Application.
"""
import pytest
from src.services.task_manager import TaskManager


def test_get_all_tasks_empty_initially():
    """Test that get_all_tasks returns an empty list when no tasks exist."""
    task_manager = TaskManager()
    
    tasks = task_manager.get_all_tasks()
    
    assert tasks == []


def test_get_all_tasks_single_task():
    """Test that get_all_tasks returns a single task when one exists."""
    task_manager = TaskManager()
    
    # Add one task
    task_id = task_manager.create_task("Test Task", "Test Description")
    
    # Get all tasks
    tasks = task_manager.get_all_tasks()
    
    # Verify the task is returned with correct properties
    assert len(tasks) == 1
    assert tasks[0]['id'] == task_id
    assert tasks[0]['title'] == "Test Task"
    assert tasks[0]['description'] == "Test Description"
    assert tasks[0]['is_completed'] is False


def test_get_all_tasks_multiple_tasks():
    """Test that get_all_tasks returns all tasks when multiple exist."""
    task_manager = TaskManager()
    
    # Add multiple tasks
    id1 = task_manager.create_task("First Task", "Description 1")
    id2 = task_manager.create_task("Second Task", "Description 2")
    id3 = task_manager.create_task("Third Task")  # No description
    
    # Get all tasks
    tasks = task_manager.get_all_tasks()
    
    # Verify all tasks are returned
    assert len(tasks) == 3
    
    # Find each task by ID and verify properties
    task_dict = {task['id']: task for task in tasks}
    
    assert task_dict[id1]['title'] == "First Task"
    assert task_dict[id1]['description'] == "Description 1"
    assert task_dict[id1]['is_completed'] is False
    
    assert task_dict[id2]['title'] == "Second Task"
    assert task_dict[id2]['description'] == "Description 2"
    assert task_dict[id2]['is_completed'] is False
    
    assert task_dict[id3]['title'] == "Third Task"
    assert task_dict[id3]['description'] == ""
    assert task_dict[id3]['is_completed'] is False


def test_get_all_tasks_after_deletion():
    """Test that get_all_tasks reflects deletions correctly."""
    task_manager = TaskManager()
    
    # Add multiple tasks
    id1 = task_manager.create_task("First Task", "Description 1")
    id2 = task_manager.create_task("Second Task", "Description 2")
    id3 = task_manager.create_task("Third Task", "Description 3")
    
    # Delete one task
    task_manager.delete_task(id2)
    
    # Get all tasks
    tasks = task_manager.get_all_tasks()
    
    # Verify only two tasks remain
    assert len(tasks) == 2
    
    # Verify the correct tasks remain
    task_ids = [task['id'] for task in tasks]
    assert id1 in task_ids
    assert id3 in task_ids
    assert id2 not in task_ids


def test_get_all_tasks_after_completion():
    """Test that get_all_tasks reflects completion status changes."""
    task_manager = TaskManager()
    
    # Add a task
    task_id = task_manager.create_task("Test Task", "Test Description")
    
    # Verify it's initially incomplete
    tasks = task_manager.get_all_tasks()
    assert len(tasks) == 1
    assert tasks[0]['is_completed'] is False
    
    # Mark as complete
    task_manager.mark_task_complete(task_id)
    
    # Verify it's now complete
    tasks = task_manager.get_all_tasks()
    assert len(tasks) == 1
    assert tasks[0]['is_completed'] is True


def test_get_all_tasks_returns_list_of_dicts():
    """Test that get_all_tasks returns a list of dictionaries with the correct structure."""
    task_manager = TaskManager()
    
    # Add a task
    task_manager.create_task("Test Task", "Test Description")
    
    # Get all tasks
    tasks = task_manager.get_all_tasks()
    
    # Verify the structure of the returned data
    assert isinstance(tasks, list)
    assert len(tasks) == 1
    
    task = tasks[0]
    assert isinstance(task, dict)
    assert 'id' in task
    assert 'title' in task
    assert 'description' in task
    assert 'is_completed' in task
    assert isinstance(task['id'], int)
    assert isinstance(task['title'], str)
    assert isinstance(task['description'], str)
    assert isinstance(task['is_completed'], bool)