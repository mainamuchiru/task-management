import re
from datetime import datetime

def validate_task_title(title):
    if not title or not title.strip():
        return False
    if len(title) < 3:
        raise ValueError("Title is too short")
    return True

def validate_task_description(description):
    if not description or not description.strip():
        return False
    if len(description) < 3:
        raise ValueError("Description is too short")
    if len(description) > 500:
        raise ValueError("Description is too long")
    return True

def validate_due_date(due_date):
    pattern = r"\b(19\d\d|20\d\d)-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])\b"
    if re.fullmatch(pattern, due_date):
        try:
            datetime.strptime(due_date, "%Y-%m-%d")
            return True
        except ValueError:
            raise ValueError("Invalid calendar date")
    return False