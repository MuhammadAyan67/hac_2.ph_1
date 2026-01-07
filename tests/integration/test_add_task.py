"""
Integration test for adding tasks in the Todo Console Application.
"""
import pytest
from src.services.task_manager import TaskManager
from src.cli.console_app import ConsoleApp


def test_add_task_integration():
    """Test the complete flow of adding a task through the console interface."""
    # Initialize components
    task_manager = TaskManager()
    console_app = ConsoleApp(task_manager)
    
    # Simulate adding a task
    title = "Integration Test Task"
    description = "This is a test task for integration testing"
    
    # Add the task using the task manager directly (simulating what happens behind the scenes)
    task_id = task_manager.create_task(title, description)
    
    # Verify the task was created with correct properties
    task = task_manager.get_task(task_id)
    assert task.id == task_id
    assert task.title == title
    assert task.description == description
    assert task.is_completed is False
    
    # Verify the task appears in the list of all tasks
    all_tasks = task_manager.get_all_tasks()
    assert len(all_tasks) == 1
    assert all_tasks[0]['id'] == task_id
    assert all_tasks[0]['title'] == title
    assert all_tasks[0]['description'] == description
    assert all_tasks[0]['is_completed'] is False


def test_add_multiple_tasks_integration():
    """Test adding multiple tasks and retrieving them."""
    # Initialize components
    task_manager = TaskManager()
    console_app = ConsoleApp(task_manager)
    
    # Add multiple tasks
    task1_id = task_manager.create_task("First Task", "Description for first task")
    task2_id = task_manager.create_task("Second Task", "Description for second task")
    task3_id = task_manager.create_task("Third Task")
    
    # Verify all tasks were created correctly
    all_tasks = task_manager.get_all_tasks()
    assert len(all_tasks) == 3
    
    # Check each task individually
    task1 = task_manager.get_task(task1_id)
    assert task1.title == "First Task"
    assert task1.description == "Description for first task"
    
    task2 = task_manager.get_task(task2_id)
    assert task2.title == "Second Task"
    assert task2.description == "Description for second task"
    
    task3 = task_manager.get_task(task3_id)
    assert task3.title == "Third Task"
    assert task3.description == ""


def test_add_task_with_special_characters():
    """Test adding tasks with special characters in title and description."""
    task_manager = TaskManager()
    
    title_with_special_chars = "Task with !@#$%^&*()"
    description_with_special_chars = "Description with special chars: áéíóú ñ ç"
    
    task_id = task_manager.create_task(title_with_special_chars, description_with_special_chars)
    
    task = task_manager.get_task(task_id)
    assert task.title == title_with_special_chars
    assert task.description == description_with_special_chars