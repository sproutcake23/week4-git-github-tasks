import argparse
from pathlib import Path

TODO_FILE = Path(__file__).with_name('todos.txt')


def load():
    if not TODO_FILE.exists():
        return []
    tasks = []
    for line in TODO_FILE.read_text().splitlines():
        if line.strip():
            tid, desc, done = line.split('|', 2)
            tasks.append({'id': int(tid), 'desc': desc, 'done': done == '1'})
    return tasks


def save(tasks):
    TODO_FILE.write_text(''.join(
        f"{t['id']}|{t['desc']}|{1 if t['done'] else 0}\n" for t in tasks
    ))


def main():
    parser = argparse.ArgumentParser(description='Simple To-Do List')
    sub = parser.add_subparsers(dest='cmd')
    args = parser.parse_args()
    if args.cmd is None:
        parser.print_help()
        return
    tasks = load()
    save(tasks)


if __name__ == '__main__':
    main()
