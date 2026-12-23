"""`complete` command for the To-Do List Manager (feature-complete)."""


def register(subparsers):
    parser = subparsers.add_parser("complete", help="Mark a task as done")
    parser.add_argument("id", type=int, help="Numeric task id")


def run(args, tasks):
    found = False
    for task in tasks:
        if task["id"] == args.id:
            task["done"] = True
            found = True
    print(f"Completed task #{args.id}" if found else f"Task #{args.id} not found.")
    return tasks
