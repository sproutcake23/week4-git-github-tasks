"""`add` command for the To-Do List Manager (feature-add)."""


def register(subparsers):
    parser = subparsers.add_parser("add", help="Add a new task")
    parser.add_argument("description", help="Task description")


def run(args, tasks):
    from storage import next_id

    if not args.description.strip():
        raise ValueError("Task description cannot be empty")
    tasks.append(
        {"id": next_id(tasks), "description": args.description.strip(), "done": False}
    )
    print(f"Added task #{next_id(tasks) - 1}: {args.description.strip()}")
    return tasks
