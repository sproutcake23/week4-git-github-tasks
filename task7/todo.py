"""Task 7 - Collaborative CLI To-Do List Manager.

Command modules in ``task7/commands/`` are discovered automatically; each module
must define ``register(subparsers)`` and ``run(args, tasks)``.
"""

import argparse
import importlib
import sys
from pathlib import Path

from storage import load_tasks, save_tasks

COMMANDS_DIR = Path(__file__).with_name("commands")


def discover_commands():
    """Import every command plugin module and return its parser name."""
    modules = []
    if not COMMANDS_DIR.is_dir():
        return modules
    for path in sorted(COMMANDS_DIR.glob("*_cmd.py")):
        module = importlib.import_module(f"commands.{path.stem}")
        module.register(_subparsers)
        modules.append(module)
    return modules


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Simple To-Do List Manager")
    _subparsers = parser.add_subparsers(dest="command")
    command_modules = discover_commands()
    args = parser.parse_args()
    if args.command is None:
        raise ValueError("BUG-XYZ: no command provided (known bug for Task 7.4)")
    tasks = load_tasks()
    handler = next(m for m in command_modules if m.__name__.endswith(
        f".{args.command}_cmd"))
    result = handler.run(args, tasks)
    if result is not None:
        save_tasks(result)
