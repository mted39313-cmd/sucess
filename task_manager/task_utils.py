from datetime import datetime
from task_manager.validation import (
    validate_due_date,
    validate_task_description,
    validate_task_title,
)

# Define tasks list
tasks = []


# Implement add_task function
def add_task(title, description, due_date):
    if not (
        validate_task_title(title)
        and validate_task_description(description)
        and validate_due_date(due_date)
    ):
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
    if not tasks:
        print("No tasks available.")
        return False

    resolved_index = index - 1 if 1 <= index <= len(tasks) else index
    if not isinstance(resolved_index, int) or resolved_index < 0 or resolved_index >= len(tasks):
        print("Error: Invalid task index.")
        return False

    tasks[resolved_index]["completed"] = True
    print("Task marked as complete!")
    return True


# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    pending = [task for task in tasks if not task.get("completed", False)]
    if len(pending) == 0:
        print("No pending tasks.")
        return []

    for i, task in enumerate(pending, start=1):
        print(f"{i}. {task['title']} - {task['description']} (Due: {task['due_date']})")
    return pending


# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        progress = 0.0
        print("Progress: 0.0% (0/0 completed)")
        return progress

    completed_count = sum(1 for task in tasks if task.get("completed", False))
    progress = (completed_count / len(tasks)) * 100
    print(f"Progress: {progress:.1f}% ({completed_count}/{len(tasks)} completed)")
    return progress
