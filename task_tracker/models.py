PRIORITIES = ["low", "medium", "high"]

GREEN  = "\033[32m"
YELLOW = "\033[33m"
RESET  = "\033[0m"


def make_task(task_id, title, priority="medium"):
    """Return a new task dict with default values."""
    return {
        "id": task_id,
        "title": title,
        "priority": priority,
        "done": False,
    }


def normalize_task(task):
    """Fill in missing fields for tasks saved before priority was added."""
    if "priority" not in task:
        task["priority"] = "medium"
    return task
