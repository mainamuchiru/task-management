from datetime import datetime

from task_manager.validation import validate_due_date, validate_task_title, validate_task_description

tasks = []

def add_task(title, description, due_date, completed="no"):
    if not validate_task_title(title):
        print("Task not added: invalid or incorrect title.")
        return
    if not validate_task_description(description):
        print("Task not added: invalid or incorrect description.")
        return
    if not validate_due_date(due_date):
        print("Task not added: invalid or incorrectly formatted due date.")
        return

    position = len(tasks) + 1
    task = {
        "id": position,
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": completed.lower() in ["yes", "1", "true", "y"]
    }
    tasks.append(task)
    print("Task added successfully!")
    
def mark_task_as_complete(index, tasks_list=None):
    if tasks_list is None:
        tasks_list = tasks
        
    if not tasks_list:
        print("No tasks available.")
        return
    if index < 0 or index >= len(tasks_list):
        print(f"Invalid index. Please enter a number between 0 and {len(tasks_list) - 1}.")
        return
    if tasks_list[index]['completed']:
        print(f"Task '{tasks_list[index]['title']}' is already marked as complete.")
        return
    tasks_list[index]['completed'] = True
    print("Task marked as complete!")
    
def view_pending_tasks(tasks_list=None):
    if tasks_list is None:
        tasks_list = tasks
        
    pending = [t for t in tasks_list if not t['completed']]
    if pending:
        print("Pending tasks:")
        for task in pending:
            print(f"Title: {task['title']} | Description: {task['description']} | Due Date: {task['due_date']} | Task Completed : No")
    else:
        print("No Pending tasks")
    
def calculate_progress(tasks_list=None):
    if tasks_list is None:
        tasks_list = tasks
        
    if not tasks_list:
        return 0.0
    
    completed = sum(1 for t in tasks_list if t['completed'])
    total = len(tasks_list)
    
    progress = (completed / total) * 100
    return progress