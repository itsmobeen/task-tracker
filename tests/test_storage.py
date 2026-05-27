import json
import pytest
from pathlib import Path
from task_tracker.storage import load_tasks, save_tasks


@pytest.fixture
def tmp_file(tmp_path):
    return tmp_path / "tasks.json"


def test_load_returns_empty_list_when_file_missing(tmp_path):
    assert load_tasks(tmp_path / "nonexistent.json") == []


def test_save_and_reload_roundtrip(tmp_file):
    tasks = [{"id": 1, "title": "Test", "priority": "low", "done": False}]
    save_tasks(tasks, tmp_file)
    assert load_tasks(tmp_file) == tasks


def test_load_normalizes_missing_priority(tmp_file):
    # Simulate a legacy task saved without the priority field
    tmp_file.write_text(json.dumps([{"id": 1, "title": "Old task", "done": False}]))
    tasks = load_tasks(tmp_file)
    assert tasks[0]["priority"] == "medium"


def test_save_writes_valid_json(tmp_file):
    tasks = [{"id": 1, "title": "Check JSON", "priority": "high", "done": True}]
    save_tasks(tasks, tmp_file)
    raw = json.loads(tmp_file.read_text())
    assert raw == tasks
