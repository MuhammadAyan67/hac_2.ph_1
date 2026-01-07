# In-Memory Python Console Todo Application

A simple command-line todo application with in-memory storage.

## Features
- Add new tasks with titles and optional descriptions
- View all tasks with their completion status
- Update existing tasks
- Mark tasks as complete
- Delete tasks

## Prerequisites
- Python 3.13+

## Installation
```bash
pip install -e .
```

Or using uv:
```bash
uv sync
```

## Usage
```bash
python src/main.py
```

## Project Structure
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
```# hac_2.ph_1
