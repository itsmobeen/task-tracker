#!/usr/bin/env python3
"""
Task Tracker - A simple command-line task manager
Tasks are saved to tasks.json in the current directory.

Usage examples:
    python3 task_tracker.py add "Buy groceries"
    python3 task_tracker.py add "Finish homework" --priority high
    python3 task_tracker.py add "Read a book" --priority low
    python3 task_tracker.py list
    python3 task_tracker.py done 1
    python3 task_tracker.py delete 2
    python3 task_tracker.py stats
"""

import json
import sys
from pathlib import Path

# The file where tasks are stored
TASKS_FILE = Path("tasks.json")

# Valid priority levels (ordered low → high for sorting)
PRIORITIES = ["low", "medium", "high"]

# ANSI color codes for terminal output
GREEN  = "\033[32m"
YELLOW = "\033[33m"
RESET  = "\033[0m"


def load_tasks():
    """Read tasks from tasks.json. Returns an empty list if the file doesn't exist."""
    if TASKS_FILE.exists():
        return json.loads(TASKS_FILE.read_text())
    return []


def save_tasks(tasks):
    """Write the tasks list to tasks.json."""
    TASKS_FILE.write_text(json.dumps(tasks, indent=2))


def add_task(title, priority="medium"):
    """Add a new task with the given title and optional priority (low/medium/high)."""
    if priority not in PRIORITIES:
        print(f"Invalid priority '{priority}'. Choose from: low, medium, high")
        return

    tasks = load_tasks()

    # Generate a new ID by incrementing the last task's ID (or start at 1)
    new_id = (tasks[-1]["id"] + 1) if tasks else 1

    task = {
        "id": new_id,
        "title": title,
        "priority": priority,
        "done": False
    }

    tasks.append(task)
    save_tasks(tasks)
    print(f"Added task #{new_id}: {title} [{priority}]")


def list_tasks():
    """Print all tasks, showing their ID, status, priority, and title."""
    tasks = load_tasks()

    if not tasks:
        print("No tasks yet. Add one with: python3 task_tracker.py add \"Your task\"")
        return

    print(f"{'ID':<5} {'Status':<10} {'Priority':<10} Title")
    print("-" * 45)
    for task in tasks:
        # Older tasks without a priority field default to "medium" for compatibility
        priority = task.get("priority", "medium")
        if task["done"]:
            color, status = GREEN, "done"
        else:
            color, status = YELLOW, "pending"
        print(f"{color}#{task['id']:<4} {status:<10} {priority:<10} {task['title']}{RESET}")


def done_task(task_id):
    """Mark a task as done by its ID."""
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            if task["done"]:
                print(f"Task #{task_id} is already marked as done.")
            else:
                task["done"] = True
                save_tasks(tasks)
                print(f"Marked task #{task_id} as done: {task['title']}")
            return

    print(f"No task found with ID #{task_id}.")


def delete_task(task_id):
    """Delete a task by its ID."""
    tasks = load_tasks()

    # Keep all tasks except the one we want to delete
    remaining = [task for task in tasks if task["id"] != task_id]

    if len(remaining) == len(tasks):
        print(f"No task found with ID #{task_id}.")
        return

    save_tasks(remaining)
    print(f"Deleted task #{task_id}.")


def show_stats():
    """Print a summary of total, completed, pending tasks, and completion percentage."""
    tasks = load_tasks()

    total = len(tasks)
    completed = sum(1 for t in tasks if t["done"])
    pending = total - completed
    percentage = (completed / total * 100) if total > 0 else 0

    print("Task Statistics")
    print("-" * 25)
    print(f"  Total tasks:      {total}")
    print(f"  Completed:        {completed}")
    print(f"  Pending:          {pending}")
    print(f"  Completion:       {percentage:.1f}%")


def print_usage():
    """Print help text showing available commands."""
    print("Usage:")
    print("  python3 task_tracker.py add <title> [--priority low|medium|high]")
    print("  python3 task_tracker.py list")
    print("  python3 task_tracker.py done <id>")
    print("  python3 task_tracker.py delete <id>")
    print("  python3 task_tracker.py stats")
    print()
    print("Examples:")
    print("  python3 task_tracker.py add \"Buy groceries\" --priority high")
    print("  python3 task_tracker.py add \"Read a book\"   --priority low")
    print("  python3 task_tracker.py add \"Reply to email\"          # defaults to medium")


def main():
    args = sys.argv[1:]  # Get command-line arguments (skip the script name)

    if not args:
        print_usage()
        return

    command = args[0]

    if command == "add":
        if len(args) < 2:
            print("Please provide a task title. Example: python3 task_tracker.py add \"Buy milk\"")
        else:
            # Extract --priority flag if present, treat the rest as the title
            remaining = args[1:]
            priority = "medium"
            if "--priority" in remaining:
                idx = remaining.index("--priority")
                if idx + 1 < len(remaining):
                    priority = remaining[idx + 1]
                    # Remove the flag and its value from the title parts
                    remaining = remaining[:idx] + remaining[idx + 2:]
                else:
                    print("Please provide a value after --priority (low, medium, or high)")
                    return
            add_task(" ".join(remaining), priority)

    elif command == "list":
        list_tasks()

    elif command == "done":
        if len(args) < 2 or not args[1].isdigit():
            print("Please provide a valid task ID. Example: python task_tracker.py done 1")
        else:
            done_task(int(args[1]))

    elif command == "delete":
        if len(args) < 2 or not args[1].isdigit():
            print("Please provide a valid task ID. Example: python task_tracker.py delete 1")
        else:
            delete_task(int(args[1]))

    elif command == "stats":
        show_stats()

    else:
        print(f"Unknown command: '{command}'")
        print_usage()


if __name__ == "__main__":
    main()
