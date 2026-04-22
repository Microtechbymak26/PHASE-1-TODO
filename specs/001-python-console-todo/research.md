# Research & Design Decisions: In-Memory Python Console Todo

**Branch**: `001-python-console-todo`  
**Date**: 2026-01-30

## Decisions

### 1. Storage Data Structure
**Decision**: Use a Python `list` of `dict`s (e.g., `[{'id': 1, 'title': '...', 'completed': False}]`).
**Rationale**: 
- **Simplicity**: A list is intuitively ordered, matching the "View Todos" requirement.
- **Constraints**: For Phase I, the data volume is small (in-memory), so the O(n) lookup cost for updates/deletes is negligible compared to the cognitive overhead of managing separate index dictionaries.
- **Principle Alignment**: Aligns with Principle I (Simplicity) and V (Readability for beginners).

### 2. ID Generation Strategy
**Decision**: Use a simple global counter variable (e.g., `next_id = 1`) that increments on every add.
**Rationale**:
- **Simplicity**: Avoids complex UUIDs or gap-filling logic.
- **Determinism**: Behavior is predictable within a session.
- **Safety**: IDs are never reused in a session (Principle III), preventing collision issues if an item is deleted and a new one added.

### 3. Input Handling
**Decision**: Wrap `input()` calls in a helper function `get_user_input(prompt, validator_func)`.
**Rationale**:
- **Stability**: Centralizes exception handling and validation loops.
- **Principle Alignment**: Aligns with Principle IV (Never crash on invalid input).

### 4. Single File Structure
**Decision**: Organize the single file `todo_app.py` into distinct sections using functions:
- `Data Model` (Classes/TypeDefs if using TypedDict, or just comments)
- `Core Logic` (add, delete, etc.)
- `IO/UI` (print_menu, get_input)
- `Main Loop`
**Rationale**:
- **Separation**: Even in a single file, logical separation (Principle II) must be maintained to allow future refactoring into multiple files (Phase II).
