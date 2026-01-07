"""
Simple test script to verify the todo app functionality.
"""
import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_todo_app():
    """Test the core functionality of the todo app."""
    try:
        # Import the required modules
        from services.task_manager import TaskManager
        from cli.console_app import ConsoleApp
        from models.task import Task
        
        print("✓ All modules imported successfully")
        
        # Test Task creation
        task = Task(id=1, title="Test Task", description="Test Description")
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        print("✓ Task creation works correctly")
        
        # Test TaskManager
        tm = TaskManager()
        
        # Test creating a task
        task_id = tm.create_task("Sample Task", "Sample Description")
        assert task_id == 1
        print("✓ Task creation via TaskManager works correctly")
        
        # Test getting all tasks
        tasks = tm.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0]['title'] == "Sample Task"
        print("✓ Retrieving all tasks works correctly")
        
        # Test updating a task
        tm.update_task(task_id, "Updated Task", "Updated Description")
        updated_task = tm.get_task(task_id)
        assert updated_task.title == "Updated Task"
        print("✓ Updating tasks works correctly")
        
        # Test marking task as complete
        tm.mark_task_complete(task_id)
        completed_task = tm.get_task(task_id)
        assert completed_task.is_completed == True
        print("✓ Marking tasks as complete works correctly")
        
        # Test deleting a task
        tm.delete_task(task_id)
        tasks = tm.get_all_tasks()
        assert len(tasks) == 0
        print("✓ Deleting tasks works correctly")
        
        print("\n🎉 All functionality tests passed!")
        print("The todo app implementation is working correctly.")
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False
    except AssertionError as e:
        print(f"❌ Assertion error: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success = test_todo_app()
    if success:
        print("\nThe todo app implementation is complete and functional.")
    else:
        print("\nThere were issues with the implementation.")