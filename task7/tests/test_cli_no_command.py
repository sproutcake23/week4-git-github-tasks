"""Regression test for BUG-XYZ (running CLI without a command must not crash)."""

import subprocess
import sys
import unittest
from pathlib import Path

CLI = Path(__file__).resolve().parents[1] / "todo.py"


class CliNoCommandTests(unittest.TestCase):
    def test_no_command_prints_help_without_error(self):
        result = subprocess.run(
            [sys.executable, str(CLI)],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0)
        self.assertIn("usage:", result.stdout)
        self.assertNotIn("BUG-XYZ", result.stderr)


if __name__ == "__main__":
    unittest.main()
