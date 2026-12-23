"""Unit tests for the Task 7 To-Do storage layer."""

import tempfile
import unittest
from pathlib import Path

import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from storage import load_tasks, next_id, save_tasks  # noqa: E402


class StorageTests(unittest.TestCase):
    def test_load_missing_file_returns_empty(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(load_tasks(Path(tmp) / "missing.txt"), [])

    def test_save_and_load_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "todos.txt"
            tasks = [
                {"id": 1, "description": "Write tests", "done": False},
                {"id": 2, "description": "Merge PR", "done": True},
            ]
            save_tasks(tasks, path)
            self.assertEqual(load_tasks(path), tasks)
            self.assertEqual(next_id(tasks), 3)


if __name__ == "__main__":
    unittest.main()
