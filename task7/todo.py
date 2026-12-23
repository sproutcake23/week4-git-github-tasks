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
    p = sub.add_parser('add')
    p.add_argument('desc')
    sub.add_parser('view')
    p = sub.add_parser('complete')
    p.add_argument('id', type=int)
    p = sub.add_parser('delete')
    p.add_argument('id', type=int)
    args = parser.parse_args()
    if args.cmd is None:
        raise ValueError('BUG-XYZ: no command provided')
    tasks = load()
    if args.cmd == 'add':
        tid = max((t['id'] for t in tasks), default=0) + 1
        tasks.append({'id': tid, 'desc': args.desc, 'done': False})
        print(f'Added #{tid}: {args.desc}')
    elif args.cmd == 'view':
        for t in tasks:
            mark = 'x' if t['done'] else ' '
            print(f'[{mark}] {t["id"]}: {t["desc"]}')
    elif args.cmd == 'complete':
        for t in tasks:
            if t['id'] == args.id:
                t['done'] = True
                print(f'Completed #{args.id}')
                break
    elif args.cmd == 'delete':
        tasks = [t for t in tasks if t['id'] != args.id]
        print(f'Deleted #{args.id}')
    save(tasks)


if __name__ == '__main__':
    main()
