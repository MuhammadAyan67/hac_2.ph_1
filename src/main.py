"""
Main entry point for the Todo Console Application.

This module initializes the application components and runs the main loop.
"""
import sys
import os
# Add the src directory to the Python path to allow imports
current_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.dirname(current_dir)
if src_dir not in sys.path:
    sys.path.insert(0, src_dir)

from services.task_manager import TaskManager
from cli.console_app import ConsoleApp


def main():
    """
    Main function to run the Todo Console Application.
    """
    print("Welcome to the Todo Application!")
    
    # Initialize components
    task_manager = TaskManager()
    console_app = ConsoleApp(task_manager)
    
    # Main application loop
    while True:
        try:
            # Display menu and get user choice
            console_app.display_menu()
            choice = console_app.get_user_choice()
            
            if choice == 1:
                # Add Task
                try:
                    title, description = console_app.add_task_prompt()
                    task_id = task_manager.create_task(title, description)
                    console_app.display_message(f"Task added successfully with ID: {task_id}")
                except ValueError as e:
                    console_app.display_message(f"Error: {e}")
            
            elif choice == 2:
                # View Tasks
                tasks = task_manager.get_all_tasks()
                console_app.display_tasks(tasks)
            
            elif choice == 3:
                # Update Task
                try:
                    task_id = console_app.get_task_id_prompt()
                    # Get the current task to show existing values
                    current_task = task_manager.get_task(task_id)
                    
                    new_title = input(f"Enter new title (current: '{current_task.title}', press Enter to keep current): ").strip()
                    new_description = input(f"Enter new description (current: '{current_task.description}', press Enter to keep current): ").strip()
                    
                    # Only update if user provided new values
                    title_to_update = new_title if new_title else None
                    description_to_update = new_description if new_description else None
                    
                    # If user pressed Enter without typing anything, treat as keeping current values
                    if new_title == "":
                        title_to_update = None
                    if new_description == "":
                        description_to_update = None
                    
                    task_manager.update_task(task_id, title_to_update, description_to_update)
                    console_app.display_message(f"Task {task_id} updated successfully")
                except KeyError as e:
                    console_app.display_message(f"Error: {e}")
                except ValueError as e:
                    console_app.display_message(f"Error: {e}")
            
            elif choice == 4:
                # Delete Task
                try:
                    task_id = console_app.get_task_id_prompt()
                    task_manager.delete_task(task_id)
                    console_app.display_message(f"Task {task_id} deleted successfully")
                except KeyError as e:
                    console_app.display_message(f"Error: {e}")
            
            elif choice == 5:
                # Mark Task Complete
                try:
                    task_id = console_app.get_task_id_prompt()
                    task_manager.mark_task_complete(task_id)
                    console_app.display_message(f"Task {task_id} marked as complete")
                except KeyError as e:
                    console_app.display_message(f"Error: {e}")
            
            elif choice == 6:
                # Exit
                console_app.display_message("Thank you for using the Todo Application!")
                break
        
        except ValueError as e:
            console_app.display_message(f"Invalid input: {e}")
        except KeyboardInterrupt:
            console_app.display_message("\nApplication interrupted. Goodbye!")
            break
        except Exception as e:
            console_app.display_message(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()