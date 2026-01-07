"""
TaskManager service for the Todo Console Application.

This module implements the in-memory repository and CRUD operations for tasks.
"""
from typing import Dict, List, Optional
import sys
import os
# Add the src directory to the path to allow imports
src_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if src_dir not in sys.path:
    sys.path.insert(0, src_dir)

from models.task import Task


class TaskManager:
    """
    Manages tasks in-memory with CRUD operations.
    
    This class provides methods to create, read, update, and delete tasks
    in an in-memory storage system.
    """
    
    def __init__(self):
        """Initialize the TaskManager with an empty task storage."""
        self._tasks: Dict[int, Task] = {}
        self._next_id = 1
    
    def create_task(self, title: str, description: str = "") -> int:
        """
        Creates a new task with the given title and optional description.
        
        Args:
            title (str): The title of the task (must not be empty)
            description (str, optional): The description of the task (defaults to empty string)
            
        Returns:
            int: The unique ID of the newly created task
            
        Raises:
            ValueError: If title is empty
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")
        
        task_id = self._next_id
        self._next_id += 1
        
        task = Task(
            id=task_id,
            title=title.strip(),
            description=description.strip() if description else "",
            is_completed=False
        )
        
        self._tasks[task_id] = task
        return task_id
    
    def get_all_tasks(self) -> List[dict]:
        """
        Retrieves all tasks currently in memory.
        
        Returns:
            List[dict]: A list of task dictionaries with keys: id, title, description, is_completed
        """
        return [
            {
                'id': task.id,
                'title': task.title,
                'description': task.description,
                'is_completed': task.is_completed
            }
            for task in self._tasks.values()
        ]
    
    def get_task(self, task_id: int) -> Task:
        """
        Retrieves a specific task by its ID.
        
        Args:
            task_id (int): The ID of the task to retrieve
            
        Returns:
            Task: The task object
            
        Raises:
            KeyError: If task_id does not exist
        """
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} does not exist")
        return self._tasks[task_id]
    
    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Updates the title and/or description of an existing task.
        
        Args:
            task_id (int): The ID of the task to update
            title (str, optional): New title for the task (if provided)
            description (str, optional): New description for the task (if provided)
            
        Returns:
            bool: True if update was successful, False otherwise
            
        Raises:
            KeyError: If task_id does not exist
        """
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} does not exist")
        
        task = self._tasks[task_id]
        
        if title is not None:
            title = title.strip()
            if not title:
                raise ValueError("Task title cannot be empty")
            task.title = title
        
        if description is not None:
            task.description = description.strip() if description else ""
        
        return True
    
    def delete_task(self, task_id: int) -> bool:
        """
        Deletes a task from memory.
        
        Args:
            task_id (int): The ID of the task to delete
            
        Returns:
            bool: True if deletion was successful, False otherwise
            
        Raises:
            KeyError: If task_id does not exist
        """
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} does not exist")
        
        del self._tasks[task_id]
        return True
    
    def mark_task_complete(self, task_id: int) -> bool:
        """
        Marks a task as completed.
        
        Args:
            task_id (int): The ID of the task to mark as complete
            
        Returns:
            bool: True if operation was successful, False otherwise
            
        Raises:
            KeyError: If task_id does not exist
        """
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} does not exist")
        
        self._tasks[task_id].is_completed = True
        return True