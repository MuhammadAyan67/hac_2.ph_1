"""
Console interface for the Todo Console Application.

This module handles user interaction through the command line interface.
"""
from typing import Tuple, List, Dict
import sys
import os
# Add the src directory to the path to allow imports
src_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if src_dir not in sys.path:
    sys.path.insert(0, src_dir)

from services.task_manager import TaskManager


class ConsoleApp:
    """
    Provides the console interface and command handlers for the todo application.
    """
    
    def __init__(self, task_manager: TaskManager):
        """
        Initialize the console application with a task manager.
        
        Args:
            task_manager (TaskManager): The task manager to use for operations
        """
        self.task_manager = task_manager
    
    def display_menu(self) -> None:
        """
        Shows the main menu options to the user.
        """
        print("\nTodo Application Menu:")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete")
        print("6. Exit")
    
    def get_user_choice(self) -> int:
        """
        Gets the user's menu selection.
        
        Returns:
            int: The selected menu option (1-6)
            
        Raises:
            ValueError: If input is not a valid integer
        """
        choice = input("Enter your choice (1-6): ").strip()
        try:
            choice_num = int(choice)
            if 1 <= choice_num <= 6:
                return choice_num
            else:
                raise ValueError("Choice must be between 1 and 6")
        except ValueError:
            raise ValueError(f"'{choice}' is not a valid menu option. Please enter a number between 1 and 6.")
    
    def add_task_prompt(self) -> Tuple[str, str]:
        """
        Prompts user for task details.
        
        Returns:
            tuple[str, str]: (title, description) entered by the user
        """
        title = input("Enter task title: ").strip()
        description = input("Enter task description (optional): ").strip()
        return title, description
    
    def get_task_id_prompt(self) -> int:
        """
        Prompts user for a task ID.
        
        Returns:
            int: The task ID entered by the user
            
        Raises:
            ValueError: If input is not a valid integer
        """
        task_id_str = input("Enter task ID: ").strip()
        try:
            return int(task_id_str)
        except ValueError:
            raise ValueError(f"'{task_id_str}' is not a valid task ID. Please enter a number.")
    
    def display_tasks(self, tasks: List[Dict]) -> None:
        """
        Displays all tasks to the user.
        
        Args:
            tasks (List[Dict]): The list of tasks to display
        """
        if not tasks:
            print("\nNo tasks found.")
            return
        
        print("\nYour Tasks:")
        print("-" * 60)
        for task in tasks:
            status = "✓" if task['is_completed'] else "○"
            print(f"ID: {task['id']} | [{status}] {task['title']}")
            if task['description']:
                print(f"     Description: {task['description']}")
            print()
    
    def display_message(self, message: str) -> None:
        """
        Displays a message to the user.
        
        Args:
            message (str): The message to display
        """
        print(f"\n{message}")