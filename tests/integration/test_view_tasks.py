"""
Integration test for viewing tasks in the Todo Console Application.
"""
import io
import sys
from contextlib import redirect_stdout
import pytest
from src.services.task_manager import TaskManager
from src.cli.console_app import ConsoleApp


def test_view_tasks_integration():
    """Test the complete flow of viewing tasks through the console interface."""
    # Initialize components
    task_manager = TaskManager()
    console_app = ConsoleApp(task_manager)
    
    # Add some tasks
    task_manager.create_task("First Task", "Description for first task")
    task_manager.create_task("Second Task", "Description for second task")
    task_manager.create_task("Third Task")  # No description
    
    # Get all tasks using the task manager
    tasks = task_manager.get_all_tasks()
    
    # Verify we have the expected number of tasks
    assert len(tasks) == 3
    
    # Verify each task has the expected properties
    titles = [task['title'] for task in tasks]
    descriptions = [task['description'] for task in tasks]
    
    assert "First Task" in titles
    assert "Second Task" in titles
    assert "Third Task" in titles
    
    assert "Description for first task" in descriptions
    assert "Description for second task" in descriptions
    # Third task has empty description


def test_view_empty_tasks_list():
    """Test viewing tasks when no tasks exist."""
    # Initialize components
    task_manager = TaskManager()
    console_app = ConsoleApp(task_manager)
    
    # Get all tasks (should be empty)
    tasks = task_manager.get_all_tasks()
    
    # Verify the list is empty
    assert len(tasks) == 0


def test_view_tasks_after_modifications():
    """Test viewing tasks after various modifications."""
    # Initialize components
    task_manager = TaskManager()
    console_app = ConsoleApp(task_manager)
    
    # Add tasks
    id1 = task_manager.create_task("Original Task 1", "Original Description 1")
    id2 = task_manager.create_task("Original Task 2", "Original Description 2")
    
    # Update one task
    task_manager.update_task(id1, "Updated Task 1", "Updated Description 1")
    
    # Mark one task as complete
    task_manager.mark_task_complete(id2)
    
    # Get all tasks
    tasks = task_manager.get_all_tasks()
    
    # Find tasks by ID and verify modifications
    task_dict = {task['id']: task for task in tasks}
    
    # Verify updated task
    assert task_dict[id1]['title'] == "Updated Task 1"
    assert task_dict[id1]['description'] == "Updated Description 1"
    assert task_dict[id1]['is_completed'] is False  # Should still be incomplete
    
    # Verify completed task
    assert task_dict[id2]['title'] == "Original Task 2"
    assert task_dict[id2]['description'] == "Original Description 2"
    assert task_dict[id2]['is_completed'] is True  # Should be complete


def test_display_tasks_formatting():
    """Test that display_tasks produces the expected output format."""
    # Initialize components
    task_manager = TaskManager()
    console_app = ConsoleApp(task_manager)
    
    # Add tasks
    task_manager.create_task("Test Task 1", "Description 1")
    task_manager.create_task("Test Task 2")  # No description
    task_manager.create_task("Test Task 3", "Description 3")
    
    # Mark one as complete
    task_manager.mark_task_complete(1)
    
    # Capture the output of display_tasks
    captured_output = io.StringIO()
    with redirect_stdout(captured_output):
        tasks = task_manager.get_all_tasks()
        console_app.display_tasks(tasks)
    
    output = captured_output.getvalue()
    
    # Verify the output contains expected elements
    assert "Your Tasks:" in output
    assert "✓" in output  # Completed task indicator
    assert "○" in output  # Incomplete task indicator
    assert "Test Task 1" in output
    assert "Test Task 2" in output
    assert "Description 1" in output
    assert "Description 3" in output