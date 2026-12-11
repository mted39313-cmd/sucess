import os

FILES = {
    "main.py": '''# Import functions from task_manager.task_utils package
from task_manager.task_utils import (
    add_task,
    calculate_progress,
    mark_task_as_complete,
    tasks,
    view_pending_tasks,
)


# Define the main function
def main():
    while True:
        print("Task Management System")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            title = input("Enter task title: ")
            description = input("Enter task description: ")
            due_date = input("Enter due date (YYYY-MM-DD): ")
            add_task(title, description, due_date)
        elif choice == "2":
            if len(tasks) == 0:
                print("No tasks available.")
                continue
            for idx, task in enumerate(tasks, start=1):
                status = "Completed" if task["completed"] else "Pending"
                print(f"{idx}. {task['title']} [{status}]")
            raw_index = input("Enter task number to mark as complete: ").strip()
            if not raw_index.isdigit():
                print("Error: Please enter a valid number.")
                continue
            mark_task_as_complete(int(raw_index), tasks)
        elif choice == "3":
            view_pending_tasks(tasks)
        elif choice == "4":
            calculate_progress(tasks)
        elif choice == "5":
            print("Exiting the program...")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
''',
    "task_manager/__init__.py": '''from .task_utils import (
    add_task,
    calculate_progress,
    mark_task_as_complete,
    tasks,
    view_pending_tasks,
)
from .validation import (
    validate_due_date,
    validate_task_description,
    validate_task_title,
)
''',
    "task_manager/validation.py": '''from datetime import datetime


def validate_task_title(title):
    if not isinstance(title, str) or len(title.strip()) == 0:
        print("Error: Task title cannot be empty.")
        return False
    return True


def validate_task_description(description):
    if not isinstance(description, str) or len(description.strip()) == 0:
        print("Error: Task description cannot be empty.")
        return False
    return True


def validate_due_date(due_date):
    if not isinstance(due_date, str) or len(due_date.strip()) == 0:
        print("Error: Due date cannot be empty.")
        return False
    try:
        datetime.strptime(due_date.strip(), "%Y-%m-%d")
        return True
    except ValueError:
        print("Error: Due date must be in YYYY-MM-DD format.")
        return False
''',
    "task_manager/task_utils.py": '''from datetime import datetime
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
''',
}


def main():
    for filepath, content in FILES.items():
        folder = os.path.dirname(filepath)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Created: {filepath}")


if __name__ == "__main__":
    main()