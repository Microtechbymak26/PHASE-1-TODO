# Data Model: In-Memory Python Console Todo

## Entities

### Todo Item
Represents a single task in the system.

| Field | Type | Required | Description | Constraints |
|-------|------|----------|-------------|-------------|
| `id` | `int` | Yes | Unique identifier | > 0, Unique within session, Auto-incrementing |
| `title` | `str` | Yes | Task description | Non-empty, Non-whitespace only |
| `completed` | `bool` | Yes | Completion status | Default: `False` |

## Storage Schema (Runtime)

The application state is held in a global list variable.

```python
# Type Hint (Conceptual)
todos: List[Dict[str, Union[int, str, bool]]] = []

# Example State
todos = [
    {"id": 1, "title": "Buy milk", "completed": False},
    {"id": 2, "title": "Walk dog", "completed": True}
]
```

## State Transitions

### Lifecycle

1. **Created**: User adds task -> `id` assigned, `completed=False`.
2. **Updated**: User changes `title` -> ID and Status remain.
3. **Completed**: User marks complete -> `completed=True`.
4. **Deleted**: User removes task -> Item removed from list.

### Constraints
- IDs are immutable once assigned.
- Completed status can go `False` -> `True`. (Reverting is not in Phase I spec requirements, but implementation usually allows toggling or is just one-way. Spec says "Mark Todo as Complete", implies one-way for now, but usually "Update" handles logic. Phase I Spec US3 says "Mark as Complete". We will assume strictly setting to True).
