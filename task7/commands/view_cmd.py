"""`view` command for the To-Do List Manager (feature-view)."""


def register(subparsers):
    parser = subparsers.add_parser("view", help="List all tasks")
    parser.add_argument("--done", action="store_true", help="Show only completed tasks")


def run(args, tasks):
    shown = [t for t in tasks if not args.done or t["done"]]
    if not shown:
        print("No tasks found.")
        return None
    for t in shown:
        status = "x" if t["done"] else " "
        print(f"[{status}] {t['id']}: {t['description']}")
    return None
