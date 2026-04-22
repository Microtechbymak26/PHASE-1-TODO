"""
In-Memory Python Console Todo Application
Version: 1.0.0
Phase: I

A simple, single-file CLI Todo application that stores tasks in memory.
"""

import sys
from typing import List, Dict, Union

# --- Data Model ---
# Type hint for a Todo item
Todo = Dict[str, Union[int, str, bool]]

# --- Global State ---
todos: List[Todo] = []
next_id: int = 1

# --- Helper Functions ---

def get_user_input(prompt: str, required: bool = True) -> str:
    """
    Get input from the user with optional validation for empty strings.
    
    Args:
        prompt: The text to display to the user.
        required: If True, loops until non-empty input is provided.
        
    Returns:
        The stripped user input string.
    """
    while True:
        try:
            value = input(prompt).strip()
            if required and not value:
                print("Error: Input cannot be empty. Please try again.")
                continue
            return value
        except (KeyboardInterrupt, EOFError):
            # Handle graceful exit on Ctrl+C or Ctrl+D during input
            print("\nOperation cancelled.")
            sys.exit(0)

def print_menu() -> None:
    """
    Display the main menu options to the console.
    """
    print("\n--- Todo App Menu ---")
    print("1. Add Todo")
    print("2. View Todos")
    print("3. Mark Complete")
    print("4. Update Todo")
    print("5. Delete Todo")
    print("6. Exit")

# --- Core Logic Functions ---

def add_todo(title: str) -> Todo:
    """
    Creates a new todo, adds it to the state, and returns it.
    
    Args:
        title: The description of the task.
        
    Returns:
        The created Todo dictionary.
    """
    global next_id
    todo: Todo = {
        "id": next_id,
        "title": title,
        "completed": False
    }
    todos.append(todo)
    next_id += 1
    return todo

def get_all_todos() -> List[Todo]:
    """
    Returns a list of all todos.
    """
    return todos

def mark_todo_complete(todo_id: int) -> bool:
    """
    Updates the completion status of a todo to True.
    Returns True if found and updated, False if ID not found.
    """
    for todo in todos:
        if todo['id'] == todo_id:
            todo['completed'] = True
            return True
    return False

def update_todo_title(todo_id: int, new_title: str) -> bool:
    """
    Updates the title of a todo.
    Returns True if found and updated, False if ID not found.
    """
    for todo in todos:
        if todo['id'] == todo_id:
            todo['title'] = new_title
            return True
    return False

def delete_todo(todo_id: int) -> bool:
    """
    Removes a todo from the state.
    Returns True if found and deleted, False if ID not found.
    """
    for index, todo in enumerate(todos):
        if todo['id'] == todo_id:
            todos.pop(index)
            return True
    return False

# --- CLI Handler Functions ---

def handle_add_todo() -> None:
    """
    Handles the UI interaction for adding a new todo.
    """
    print("\n--- Add New Todo ---")
    title = get_user_input("Enter todo title: ")
    todo = add_todo(title)
    print(f"Todo added successfully: [ID: {todo['id']}] {todo['title']}")

def handle_view_todos() -> None:
    """
    Handles the UI interaction for viewing todos.
    """
    print("\n--- List of Todos ---")
    todo_list = get_all_todos()
    if not todo_list:
        print("No todos available.")
        return

    for todo in todo_list:
        status = "[x]" if todo['completed'] else "[ ]"
        print(f"{status} [ID: {todo['id']}] {todo['title']}")

def handle_complete_todo() -> None:
    """
    Handles the UI interaction for marking a todo as complete.
    """
    print("\n--- Mark Todo Complete ---")
    id_str = get_user_input("Enter ID to complete: ")
    try:
        todo_id = int(id_str)
    except ValueError:
        print("Error: Invalid ID. Please enter a number.")
        return

    if mark_todo_complete(todo_id):
        print("Todo marked as complete.")
    else:
        print("Error: ID not found.")

def handle_update_todo() -> None:
    """
    Handles the UI interaction for updating a todo's title.
    """
    print("\n--- Update Todo ---")
    id_str = get_user_input("Enter ID to update: ")
    try:
        todo_id = int(id_str)
    except ValueError:
        print("Error: Invalid ID. Please enter a number.")
        return

    new_title = get_user_input("Enter new title: ")
    
    if update_todo_title(todo_id, new_title):
        print("Todo updated successfully.")
    else:
        print("Error: ID not found.")

def handle_delete_todo() -> None:
    """
    Handles the UI interaction for deleting a todo.
    """
    print("\n--- Delete Todo ---")
    id_str = get_user_input("Enter ID to delete: ")
    try:
        todo_id = int(id_str)
    except ValueError:
        print("Error: Invalid ID. Please enter a number.")
        return

    if delete_todo(todo_id):
        print("Todo deleted successfully.")
    else:
        print("Error: ID not found.")

# --- Main Application Loop ---

def main() -> None:
    """
    Main entry point for the application.
    Initializes the application loop.
    """
    print("Welcome to the In-Memory Python Console Todo App!")

    while True:
        try:
            print_menu()
            choice = get_user_input("Enter your choice (1-6): ")

            if choice == '1':
                handle_add_todo()
            elif choice == '2':
                handle_view_todos()
            elif choice == '3':
                handle_complete_todo()
            elif choice == '4':
                handle_update_todo()
            elif choice == '5':
                handle_delete_todo()
            elif choice == '6':
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            print("Please try again.")

if __name__ == "__main__":
    main()