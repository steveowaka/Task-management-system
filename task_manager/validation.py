from datetime import datetime

def validate_task_title(title):
    """Return True when the task title contains non-whitespace text."""
    if not isinstance(title, str) or not title.strip():
        print("Error: Task title cannot be empty.")
        return False
    return True
    
def validate_task_description(description):
    """Return True when the task description contains non-whitespace text."""
    if not isinstance(description, str) or not description.strip():
        print("Error: Task description cannot be empty.")
        return False
    return True
   
    
def validate_due_date(due_date):
    """Return True when due_date is a real date in YYYY-MM-DD format."""
    if not isinstance(due_date, str):
        print("Error: Due date must be entered as YYYY-MM-DD.")
        return False

    try:
        parsed_date = datetime.strptime(due_date.strip(), "%Y-%m-%d")
    
        if parsed_date.strftime("%Y-%m-%d") != due_date.strip():
            raise ValueError
    except ValueError:
        print("Error: Invalid due date. Use YYYY-MM-DD (for example, 2026-12-31).")
        return False

    return True