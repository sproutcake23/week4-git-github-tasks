"""Simple file-backed storage for the Task 7 To-Do List Manager."""

from pathlib import Path

DEFAULT_TODO_FILE = Path(__file__).with_name("todos.txt")


def load_tasks(path: Path = DEFAULT_TODO_FILE) -> list[dict]:
    """Load tasks from a pipe-delimited text file.

    Format per line: ``id|description|done`` where done is ``0`` or ``1``.
    """
    tasks = []
    if not path.exists():
        return tasks
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        task_id, description, done = line.split("|", 2)
        tasks.append(
            {"id": int(task_id), "description": description, "done": done == "1"}
        )
    return tasks


def save_tasks(tasks: list[dict], path: Path = DEFAULT_TODO_FILE) -> None:
    """Write tasks back to the pipe-delimited text file."""
    lines = [
        f"{t['id']}|{t['description']}|{1 if t['done'] else 0}" for t in tasks
    ]
    path.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")


def next_id(tasks: list[dict]) -> int:
    """Return the next available integer task id."""
    return max((t["id"] for t in tasks), default=0) + 1
