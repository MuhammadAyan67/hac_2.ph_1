# Quickstart Guide: In-Memory Python Console Todo Application

## Prerequisites
- Python 3.13+ installed on your system
- Basic familiarity with command-line interfaces

## Setup Instructions

1. **Clone or download the project**
   ```bash
   git clone [repository-url]
   cd [project-directory]
   ```

2. **Install dependencies using UV** (if not already installed):
   ```bash
   pip install uv
   ```

3. **Install project dependencies**:
   ```bash
   uv sync
   ```
   
   Or if using a requirements.txt file:
   ```bash
   uv pip install -r requirements.txt
   ```

## Running the Application

1. **Navigate to the project directory**
   ```bash
   cd [project-directory]
   ```

2. **Run the application**
   ```bash
   python src/main.py
   ```
   
   Or if the project is packaged differently:
   ```bash
   python -m src.main
   ```

## Using the Application

Once the application starts, you'll see a menu with the following options:

```
Todo Application Menu:
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Exit
```

### Adding a Task
1. Select option `1` from the menu
2. Enter the task title when prompted (required)
3. Optionally enter a description when prompted (can be left blank)
4. The system will assign a unique ID and mark the task as incomplete

### Viewing Tasks
1. Select option `2` from the menu
2. All tasks will be displayed with their ID, title, description, and completion status

### Updating a Task
1. Select option `3` from the menu
2. Enter the Task ID of the task you want to update
3. Enter the new title (or press Enter to keep the current title)
4. Enter the new description (or press Enter to keep the current description)

### Deleting a Task
1. Select option `4` from the menu
2. Enter the Task ID of the task you want to delete
3. Confirm the deletion if prompted

### Marking a Task as Complete
1. Select option `5` from the menu
2. Enter the Task ID of the task you want to mark as complete
3. The task status will be updated immediately

### Exiting the Application
1. Select option `6` from the menu
2. The application will terminate (all data will be lost)

## Troubleshooting

### Common Issues
- **Python version**: Ensure you're using Python 3.13 or higher
- **Missing dependencies**: Run `uv sync` or install requirements again
- **Permission errors**: Ensure you have read/write permissions in the project directory

### Error Messages
- **Invalid Task ID**: The ID you entered doesn't correspond to any existing task
- **Empty title**: When adding a task, the title cannot be empty
- **Invalid menu selection**: Enter a number between 1 and 6

## Development

### Running Tests
```bash
python -m pytest tests/
```

### Project Structure
```
src/
├── models/
│   └── task.py          # Task entity definition
├── services/
│   └── task_manager.py  # In-memory repository and CRUD operations
├── cli/
│   └── console_app.py   # Console interface and command handlers
└── main.py              # Application entry point

tests/
├── unit/
│   ├── models/
│   │   └── test_task.py
│   └── services/
│       └── test_task_manager.py
├── integration/
│   └── test_console_flow.py
└── conftest.py
```