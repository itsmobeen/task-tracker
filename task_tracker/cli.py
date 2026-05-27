import sys

from .models import PRIORITIES, GREEN, YELLOW, RESET, make_task
from .storage import load_tasks, save_tasks


def add_task(title, priority="medium"):
    """Add a new task with the given title and optional priority (low/medium/high)."""
    if priority not in PRIORITIES:
        print(f"Invalid priority '{priority}'. Choose from: low, medium, high")
        return

    tasks = load_tasks()
    new_id = (tasks[-1]["id"] + 1) if tasks else 1
    tasks.append(make_task(new_id, title, priority))
    save_tasks(tasks)
    print(f"Added task #{new_id}: {title} [{priority}]")


def list_tasks():
    """Print all tasks, showing their ID, status, priority, and title."""
    tasks = load_tasks()

    if not tasks:
        print('No tasks yet. Add one with: python3 -m task_tracker add "Your task"')
        return

    print(f"{'ID':<5} {'Status':<10} {'Priority':<10} Title")
    print("-" * 45)
    for task in tasks:
        if task["done"]:
            color, status = GREEN, "done"
        else:
            color, status = YELLOW, "pending"
        print(f"{color}#{task['id']:<4} {status:<10} {task['priority']:<10} {task['title']}{RESET}")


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
    remaining = [t for t in tasks if t["id"] != task_id]

    if len(remaining) == len(tasks):
        print(f"No task found with ID #{task_id}.")
        return

    save_tasks(remaining)
    print(f"Deleted task #{task_id}.")


def search_tasks(query):
    """Print all tasks whose title contains query (case-insensitive)."""
    tasks = load_tasks()
    query_lower = query.lower()
    matches = [t for t in tasks if query_lower in t["title"].lower()]

    if not matches:
        print(f'No tasks found matching "{query}".')
        return

    print(f"{'ID':<5} {'Status':<10} {'Priority':<10} Title")
    print("-" * 45)
    for task in matches:
        if task["done"]:
            color, status = GREEN, "done"
        else:
            color, status = YELLOW, "pending"
        print(f"{color}#{task['id']:<4} {status:<10} {task['priority']:<10} {task['title']}{RESET}")


def show_stats():
    """Print a summary of total, completed, and pending tasks."""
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
    print("  python3 -m task_tracker add <title> [--priority low|medium|high]")
    print("  python3 -m task_tracker list")
    print("  python3 -m task_tracker done <id>")
    print("  python3 -m task_tracker delete <id>")
    print("  python3 -m task_tracker stats")
    print("  python3 -m task_tracker search <query>")
    print()
    print("Examples:")
    print('  python3 -m task_tracker add "Buy groceries" --priority high')
    print('  python3 -m task_tracker add "Read a book"   --priority low')
    print('  python3 -m task_tracker add "Reply to email"   # defaults to medium')


def main(args=None):
    if args is None:
        args = sys.argv[1:]

    if not args:
        print_usage()
        return

    command = args[0]

    if command == "add":
        if len(args) < 2:
            print('Please provide a task title. Example: python3 -m task_tracker add "Buy milk"')
        else:
            remaining = args[1:]
            priority = "medium"
            if "--priority" in remaining:
                idx = remaining.index("--priority")
                if idx + 1 < len(remaining):
                    priority = remaining[idx + 1]
                    remaining = remaining[:idx] + remaining[idx + 2:]
                else:
                    print("Please provide a value after --priority (low, medium, or high)")
                    return
            add_task(" ".join(remaining), priority)

    elif command == "list":
        list_tasks()

    elif command == "done":
        if len(args) < 2 or not args[1].isdigit():
            print("Please provide a valid task ID. Example: python3 -m task_tracker done 1")
        else:
            done_task(int(args[1]))

    elif command == "delete":
        if len(args) < 2 or not args[1].isdigit():
            print("Please provide a valid task ID. Example: python3 -m task_tracker delete 1")
        else:
            delete_task(int(args[1]))

    elif command == "stats":
        show_stats()

    elif command == "search":
        if len(args) < 2:
            print("Please provide a search query. Example: python3 -m task_tracker search groceries")
        else:
            search_tasks(" ".join(args[1:]))

    else:
        print(f"Unknown command: '{command}'")
        print_usage()
