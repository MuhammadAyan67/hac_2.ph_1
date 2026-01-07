# API Contract: Todo Console Application

## Overview
This document specifies the functional interfaces for the Todo Console Application. Since this is a console application without a traditional API, these represent the internal service contracts that define how different components interact.

## Service: TaskManager

### Methods

#### create_task(title: str, description: str = "") -> int
- **Purpose**: Creates a new task with the given title and optional description
- **Parameters**:
  - `title` (str, required): The title of the task (must not be empty)
  - `description` (str, optional): The description of the task (defaults to empty string)
- **Returns**: int - The unique ID of the newly created task
- **Exceptions**: ValueError if title is empty
- **Post-condition**: Task exists in memory with 'is_completed' set to False

#### get_all_tasks() -> List[dict]
- **Purpose**: Retrieves all tasks currently in memory
- **Returns**: List[dict] - A list of task dictionaries with keys: id, title, description, is_completed
- **Post-condition**: None

#### get_task(task_id: int) -> dict
- **Purpose**: Retrieves a specific task by its ID
- **Parameters**:
  - `task_id` (int, required): The ID of the task to retrieve
- **Returns**: dict - A task dictionary with keys: id, title, description, is_completed
- **Exceptions**: KeyError if task_id does not exist

#### update_task(task_id: int, title: str = None, description: str = None) -> bool
- **Purpose**: Updates the title and/or description of an existing task
- **Parameters**:
  - `task_id` (int, required): The ID of the task to update
  - `title` (str, optional): New title for the task (if provided)
  - `description` (str, optional): New description for the task (if provided)
- **Returns**: bool - True if update was successful, False otherwise
- **Exceptions**: KeyError if task_id does not exist

#### delete_task(task_id: int) -> bool
- **Purpose**: Deletes a task from memory
- **Parameters**:
  - `task_id` (int, required): The ID of the task to delete
- **Returns**: bool - True if deletion was successful, False otherwise
- **Exceptions**: KeyError if task_id does not exist
- **Post-condition**: Task no longer exists in memory

#### mark_task_complete(task_id: int) -> bool
- **Purpose**: Marks a task as completed
- **Parameters**:
  - `task_id` (int, required): The ID of the task to mark as complete
- **Returns**: bool - True if operation was successful, False otherwise
- **Exceptions**: KeyError if task_id does not exist
- **Post-condition**: Task's 'is_completed' attribute is set to True

## Service: ConsoleInterface

### Methods

#### display_menu() -> None
- **Purpose**: Shows the main menu options to the user
- **Returns**: None
- **Side effects**: Prints menu to console

#### get_user_choice() -> int
- **Purpose**: Gets the user's menu selection
- **Returns**: int - The selected menu option (1-6)
- **Exceptions**: ValueError if input is not a valid integer

#### add_task_prompt() -> tuple[str, str]
- **Purpose**: Prompts user for task details
- **Returns**: tuple[str, str] - (title, description) entered by the user

#### get_task_id_prompt() -> int
- **Purpose**: Prompts user for a task ID
- **Returns**: int - The task ID entered by the user
- **Exceptions**: ValueError if input is not a valid integer

#### display_tasks(tasks: List[dict]) -> None
- **Purpose**: Displays all tasks to the user
- **Parameters**:
  - `tasks` (List[dict]): The list of tasks to display
- **Returns**: None
- **Side effects**: Prints task list to console

#### display_message(message: str) -> None
- **Purpose**: Displays a message to the user
- **Parameters**:
  - `message` (str): The message to display
- **Returns**: None
- **Side effects**: Prints message to console