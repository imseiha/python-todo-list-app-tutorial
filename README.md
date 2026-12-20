# To-Do List Application (Python CLI)

A simple, command-line To-Do List application built in Python. This is my first Python project, designed to practice Object-Oriented Programming (OOP), file handling with JSON, and basic CRUD (Create, Read, Update, Delete) operations.

## Features

- **Add Tasks:** Create new tasks with automatic ID assignment and creation timestamps.
- **View Tasks:** Display all tasks cleanly with completion status indicators (`[✓]` for completed, `[ ]` for pending).
- **Complete Tasks:** Mark specific tasks as completed using their task ID.
- **Delete Tasks:** Remove unwanted tasks by ID.
- **Persistent Storage:** Automatically saves and loads tasks from a local `tasks.json` file so your data is preserved between sessions.

## Prerequisites

- **Python 3.x** installed on your system.
- No external libraries are required (uses Python's built-in `json` and `datetime` modules).

## How to Run

1. **Clone the repository** (or download the script):
   ```bash
   git clone https://github.com
   cd your-repo-name
   ```

2. **Run the application:**
   ```bash
   python todo_app.py
   ```
   *(Note: Replace `todo_app.py` with your actual Python filename if different.)*

## Usage Example

```text
=== To-Do list Application ===
1. Add task
2. View task
3. Complete task
4. Delete task
5. Exit
Enter choice (1-5): 1
Enter task description: Learn Python OOP
Task 'Learn Python OOP' added succesfully...!
```

## Project Structure

```text
├── todo_app.py    # Main application script containing the Todolist class
├── tasks.json     # Auto-generated JSON file storing task data
└── README.md      # Project documentation
```

## Future Improvements

- Prevent duplicate task IDs when tasks are deleted and new ones are added.
- Add task priority levels and due dates.
- Filter tasks by status (completed vs. pending).
