"""`delete` command for the To-Do List Manager (feature-delete)."""


def register(subparsers):
    parser = subparsers.add_parser("delete", help="Delete a task by id")
    parser.add_argument("id", type=int, help="Numeric task id")


def run(args, tasks):
    remaining = [t for t in tasks if t["id"] != args.id]
    if len(remaining) == len(tasks):
        print(f"Task #{args.id} not found.")
    else:
        print(f"Deleted task #{args.id}")
    return remaining
