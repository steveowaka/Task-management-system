from datetime import datetime

def validate_task_title(title):
    """Return True when the task title contains non-whitespace text."""
    if not isinstance(title, str):
        raise ValueError("Error: Task title must be a string.")
    if len(title.strip()) == 0:
         raise ValueError("Error: Task title cannot be empty.")
    return True
    
def validate_task_description(description):
    """Return True when the task description contains non-whitespace text."""
    if not isinstance(description, str):
        raise ValueError("Error: Task description must be a string.")
    if len(description.strip()) == 0:
        raise ValueError("Error: Task description cannot be empty.")
    return True
   
    
def validate_due_date(due_date):
    """Return True when due_date is a real date in YYYY-MM-DD format."""
    if not isinstance(due_date, str):
         raise ValueError("Error: Due date must be entered as YYYY-MM-DD.")
    if len(due_date.strip()) == 0:
        raise ValueError("Error: Due date must be entered as YYYY-MM-DD.")

    try:
        parsed_date = datetime.strptime(due_date.strip(), "%Y-%m-%d")
    
        if parsed_date.strftime("%Y-%m-%d") != due_date.strip():
            raise ValueError
    except ValueError:
          raise ValueError("Error: Invalid due date. Use YYYY-MM-DD (for example, 2026-12-31).")
        

    return True