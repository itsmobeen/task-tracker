import json
from pathlib import Path

from .models import normalize_task

TASKS_FILE = Path("tasks.json")


def load_tasks(path=TASKS_FILE):
    """Read tasks from a JSON file. Returns an empty list if the file doesn't exist."""
    p = Path(path)
    if p.exists():
        tasks = json.loads(p.read_text())
        return [normalize_task(t) for t in tasks]
    return []


def save_tasks(tasks, path=TASKS_FILE):
    """Write the tasks list to a JSON file."""
    Path(path).write_text(json.dumps(tasks, indent=2))
