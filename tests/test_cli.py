import pytest
from unittest.mock import patch
from task_tracker.cli import add_task, list_tasks, done_task, delete_task, show_stats, search_tasks


@pytest.fixture(autouse=True)
def isolated_storage(tmp_path, monkeypatch):
    """Redirect all storage calls to a temp file so tests don't touch tasks.json."""
    tmp_file = tmp_path / "tasks.json"
    import task_tracker.storage as storage_mod
    import task_tracker.cli as cli_mod
    monkeypatch.setattr(storage_mod, "TASKS_FILE", tmp_file)
    monkeypatch.setattr(cli_mod, "load_tasks", lambda: storage_mod.load_tasks(tmp_file))
    monkeypatch.setattr(cli_mod, "save_tasks", lambda tasks: storage_mod.save_tasks(tasks, tmp_file))


# --- add_task ---

def test_add_task_creates_task(capsys):
    add_task("Buy milk")
    out = capsys.readouterr().out
    assert "Added task #1" in out
    assert "Buy milk" in out
    assert "[medium]" in out


def test_add_task_respects_priority(capsys):
    add_task("Urgent thing", priority="high")
    out = capsys.readouterr().out
    assert "[high]" in out


def test_add_task_increments_id(capsys):
    add_task("First")
    add_task("Second")
    out = capsys.readouterr().out
    assert "task #2" in out


def test_add_task_rejects_bad_priority(capsys):
    add_task("Bad task", priority="urgent")
    out = capsys.readouterr().out
    assert "Invalid priority" in out


# --- list_tasks ---

def test_list_tasks_empty(capsys):
    list_tasks()
    out = capsys.readouterr().out
    assert "No tasks yet" in out


def test_list_tasks_shows_added_task(capsys):
    add_task("Read a book", priority="low")
    capsys.readouterr()  # discard add output
    list_tasks()
    out = capsys.readouterr().out
    assert "Read a book" in out
    assert "low" in out


# --- done_task ---

def test_done_task_marks_complete(capsys):
    add_task("Finish report")
    capsys.readouterr()
    done_task(1)
    out = capsys.readouterr().out
    assert "Marked task #1 as done" in out


def test_done_task_already_done(capsys):
    add_task("Already done")
    done_task(1)
    capsys.readouterr()
    done_task(1)
    out = capsys.readouterr().out
    assert "already marked as done" in out


def test_done_task_not_found(capsys):
    done_task(99)
    out = capsys.readouterr().out
    assert "No task found" in out


# --- delete_task ---

def test_delete_task_removes_it(capsys):
    add_task("Delete me")
    capsys.readouterr()
    delete_task(1)
    out = capsys.readouterr().out
    assert "Deleted task #1" in out


def test_delete_task_not_found(capsys):
    delete_task(99)
    out = capsys.readouterr().out
    assert "No task found" in out


# --- show_stats ---

def test_show_stats_empty(capsys):
    show_stats()
    out = capsys.readouterr().out
    assert "0" in out
    assert "0.0%" in out


# --- search_tasks ---

def test_search_finds_matching_task(capsys):
    add_task("Buy groceries")
    capsys.readouterr()
    search_tasks("groceries")
    out = capsys.readouterr().out
    assert "Buy groceries" in out


def test_search_is_case_insensitive(capsys):
    add_task("Buy Groceries")
    capsys.readouterr()
    search_tasks("GROCERIES")
    out = capsys.readouterr().out
    assert "Buy Groceries" in out


def test_search_returns_only_matches(capsys):
    add_task("Buy groceries")
    add_task("Finish homework")
    capsys.readouterr()
    search_tasks("groceries")
    out = capsys.readouterr().out
    assert "Buy groceries" in out
    assert "Finish homework" not in out


def test_search_no_match(capsys):
    add_task("Buy groceries")
    capsys.readouterr()
    search_tasks("dentist")
    out = capsys.readouterr().out
    assert "No tasks found" in out


def test_search_empty_task_list(capsys):
    search_tasks("anything")
    out = capsys.readouterr().out
    assert "No tasks found" in out


def test_show_stats_counts_correctly(capsys):
    add_task("One")
    add_task("Two")
    done_task(1)
    capsys.readouterr()
    show_stats()
    out = capsys.readouterr().out
    assert "Total tasks:      2" in out
    assert "Completed:        1" in out
    assert "Pending:          1" in out
    assert "50.0%" in out
