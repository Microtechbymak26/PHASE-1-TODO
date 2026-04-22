# CLI Interface & Internal Contracts

Since this is a single-file CLI application, the "Contracts" are the internal function signatures that implement the User Stories.

## Core Logic Contracts

These functions handle the business logic and state manipulation. They MUST NOT perform I/O (print/input).

```python
def add_todo(title: str) -> dict:
    """
    Creates a new todo, adds it to the state, and returns it.
    Raises ValueError if title is empty.
    """
    pass

def get_all_todos() -> list[dict]:
    """
    Returns a list of all todos.
    """
    pass

def get_todo_by_id(todo_id: int) -> dict | None:
    """
    Returns a todo by ID, or None if not found.
    """
    pass

def mark_todo_complete(todo_id: int) -> bool:
    """
    Updates the completion status of a todo to True.
    Returns True if found and updated, False if ID not found.
    """
    pass

def update_todo_title(todo_id: int, new_title: str) -> bool:
    """
    Updates the title of a todo.
    Returns True if found and updated, False if ID not found.
    Raises ValueError if new_title is empty.
    """
    pass

def delete_todo(todo_id: int) -> bool:
    """
    Removes a todo from the state.
    Returns True if found and deleted, False if ID not found.
    """
    pass
```

## CLI Interaction Map

| User Action | Menu Option | Input Prompt | Success Output | Error Output |
|-------------|-------------|--------------|----------------|--------------|
| **Add** | `1. Add Todo` | `Enter title: ` | `Todo added successfully.` | `Title cannot be empty.` |
| **View** | `2. View Todos` | N/A | List of `[ID] [x] Title` | `No todos available.` |
| **Complete** | `3. Mark Complete` | `Enter ID to complete: ` | `Todo marked as complete.` | `ID not found.` / `Invalid ID.` |
| **Update** | `4. Update Todo` | `Enter ID to update: `<br>`Enter new title: ` | `Todo updated successfully.` | `ID not found.` / `Title cannot be empty.` |
| **Delete** | `5. Delete Todo` | `Enter ID to delete: ` | `Todo deleted successfully.` | `ID not found.` |
| **Exit** | `6. Exit` | N/A | `Goodbye!` | N/A |

## Error Handling

All I/O functions must wrap inputs in `try/except ValueError` for integer conversion (IDs) and generic safety.
