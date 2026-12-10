from datetime import datetime

# Import validation functions
from .validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date,
)

# Define tasks list
tasks = []

# Implement add_task function
def add_task(title, description, due_date):
    """Validate task details and add a new task to the tasks list."""
    if not validate_task_title(title):
            return False
    if not validate_task_description(description):
            return False
    if not validate_due_date(due_date):
            return False

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date.strip(),
        "completed": False,
     }
    tasks.append(task)
    print("Task added successfully!")
    return True
    
# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    """Mark the task at the zero-based index as complete."""
    if not isinstance(index, int) or index < 0 or index >= len(tasks):
        print("Error: Invalid task number. Please choose an existing task.")
        return False

    if tasks[index]["completed"]:
        print("This task is already marked as complete.")
        return False

    tasks[index]["completed"] = True 
    print("Task marked as complete!")
    return False
    
# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    """Display tasks that have not yet been completed."""
    pending_tasks = [task for task in tasks if not task["completed"]]

    if not pending_tasks:
        print("There are no pending tasks.")
        return pending_tasks

    print("\nPending Tasks:")
    for number, task in enumerate(pending_tasks, start=1):
        print(f"{number}. {task['title']}")
        print(f"   Description: {task['description']}")
        print(f"   Due date: {task['due_date']}")

    return pending_tasks


# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    """Return the percentage of tasks that have been completed."""
    if not tasks:
        progress = 0
    else:
        completed_count = sum(1 for task in tasks if task["completed"])
        progress = (completed_count / len(tasks)) * 100

    return round(progress, 2)