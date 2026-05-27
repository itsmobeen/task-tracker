# Task Tracker

A beginner-friendly command-line task manager, built as a Git practice project.

## Setup

```bash
git clone <repo-url>
cd git-practice-task-tracker
python3 -m task_tracker        # verify it runs
```

No dependencies beyond the Python standard library. Tests require `pytest`:

```bash
pip3 install pytest
```

## Usage

All commands run with `python3 -m task_tracker <command>`.

### Add a task

```bash
python3 -m task_tracker add "Buy groceries"
# Added task #1: Buy groceries [medium]

python3 -m task_tracker add "Finish report" --priority high
# Added task #2: Finish report [high]

python3 -m task_tracker add "Read a book" --priority low
# Added task #3: Read a book [low]
```

Priority defaults to `medium` if omitted. Valid values: `low`, `medium`, `high`.

### List all tasks

```bash
python3 -m task_tracker list
# ID    Status     Priority   Title
# ---------------------------------------------
# #1    pending    medium     Buy groceries
# #2    pending    high       Finish report
# #3    pending    low        Read a book
```

Done tasks are shown in green; pending tasks in yellow.

### Mark a task as done

```bash
python3 -m task_tracker done 1
# Marked task #1 as done: Buy groceries
```

### Delete a task

```bash
python3 -m task_tracker delete 2
# Deleted task #2.
```

### Search tasks

```bash
python3 -m task_tracker search groceries
# ID    Status     Priority   Title
# ---------------------------------------------
# #1    pending    medium     Buy groceries
```

Search is case-insensitive and matches any part of the title.

### View statistics

```bash
python3 -m task_tracker stats
# Task Statistics
# -------------------------
#   Total tasks:      3
#   Completed:        1
#   Pending:          2
#   Completion:       33.3%
```

## Project structure

```
task_tracker/
  __init__.py       # makes task_tracker a package
  models.py         # task data structure, constants, helpers
  storage.py        # load/save tasks to tasks.json
  cli.py            # commands (add, list, done, delete, stats, search)
  __main__.py       # entry point for python3 -m task_tracker

tests/
  test_storage.py   # tests for load/save behavior
  test_cli.py       # tests for each command
```

## Running tests

```bash
python3 -m pytest tests/ -v
```

## Data

Tasks are stored in `tasks.json` in the directory where you run the command.
