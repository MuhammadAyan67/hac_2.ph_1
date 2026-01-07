"""
Task entity definition for the Todo Console Application.

This module defines the Task data structure with its attributes and basic validation.
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """
    Represents a task in the todo application.
    
    Attributes:
        id (int): Unique identifier for the task
        title (str): Brief description of the task (required)
        description (str): Detailed information about the task (optional)
        is_completed (bool): Indicates whether the task has been completed
    """
    id: int
    title: str
    description: Optional[str] = ""
    is_completed: bool = False

    def __post_init__(self):
        """Validate the task after initialization."""
        if not self.title or not self.title.strip():
            raise ValueError("Task title cannot be empty")