# Project Overview

This project is a modular Python application organized under the `src/memory` directory, following a layered architecture with clear separation of concerns:

## Folder Structure

- **src/memory/controllers/**: Handles business logic and user interactions.
- **src/memory/entities/**: Defines data models/entities.
- **src/memory/managers/**: Encapsulates domain logic and operations.
- **src/memory/repositories/**: Manages data persistence and access.
- **src/memory/utils/**: Provides utility functions and constants.
- **src/memory/views/**: Contains UI/dialog components and related logic.

## Libraries and Frameworks

- **Flask**: A lightweight WSGI web application framework for Python.
- **SQLAlchemy**: The Python SQL toolkit and Object-Relational Mapping (ORM) system.
- **Pandas**: A fast, powerful, flexible, and easy-to-use open-source data analysis and manipulation tool.
- **PyQt**: A set of Python bindings for The Qt Company's Qt application framework.

## Coding Standards

- **Indentation**: 4 spaces per indentation level.
- **Line Length**: Prefer lines under 100 characters.
- **Imports**: Use absolute imports within the `memory` package. Group standard, third-party, and local imports.
- **Classes**: Use PascalCase for class names (e.g., `MessageRepository`).
- **Functions/Methods**: Use snake_case for function and method names (e.g., `get_user_by_id`).
- **Variables**: Use descriptive, snake_case variable names (e.g., `user_id`, `note_text`).
- **Constants**: Use UPPER_SNAKE_CASE for constants (e.g., `MAX_MESSAGE_LENGTH`).
- **Docstrings**: Use triple double-quoted docstrings for modules, classes, and functions.
- **Type Hints**: Use Python type hints for function signatures and return types where possible.

## Best Practices

- **Separation of Concerns**: Keep controllers, managers, repositories, and entities focused on their respective responsibilities.
- **Error Handling**: Use exceptions for error handling; avoid bare excepts.
- **Testing**: Place tests in files prefixed with `test_` (e.g., `test_hash.py`).
- **PyCache**: Ignore `__pycache__` directories in code generation and navigation.

## Copilot Instructions

- Suggest code that matches the described structure and naming conventions.
- Prefer modular, testable code with clear separation between layers.
- When generating new files, place them in the appropriate subdirectory under `src/memory/`.
- Use type hints and docstrings in all new functions and classes.
- For UI/dialog code, use the `views/` directory and follow the existing dialog/component patterns.
- For utility functions, use or extend `utils/`.
- For new entities, add to `entities/` and follow the existing class style.
- For new repositories, inherit from `abstract_repository.py` if applicable.
- For new tests, place them in `src/` with a `test_` prefix.
- Ensure that all new code is consistent with the existing codebase in terms of style and structure.
