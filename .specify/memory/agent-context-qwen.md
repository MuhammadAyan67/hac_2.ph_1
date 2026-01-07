# Todo In-Memory Console App Development Guidelines

Auto-generated from all feature plans. Last updated: 01/07/2026

## Active Technologies

- Python 3.13+
- Standard library only (no external dependencies for core functionality)
- pytest for testing
- UV for dependency management

## Project Structure

```text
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

## Commands

- `python src/main.py` - Run the application
- `python -m pytest tests/` - Run all tests
- `uv sync` - Install dependencies
- `python -m pytest tests/unit/` - Run unit tests only
- `python -m pytest tests/integration/` - Run integration tests only

## Code Style

- Follow PEP 8 guidelines
- Use type hints for all function signatures
- Write docstrings for all classes and functions
- Use meaningful variable and function names
- Keep functions focused on a single responsibility
- Use f-strings for string formatting

## Recent Changes

- 001-todo-app: Implemented core CRUD functionality for in-memory todo application
- Added Task entity with id, title, description, and completion status
- Created TaskManager service for in-memory storage and operations
- Built console interface with menu-driven interaction

<!-- MANUAL ADDITIONS START -->
<!-- MANUAL ADDITIONS END -->