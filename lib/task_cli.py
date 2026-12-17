"""Command-line interface for adding and completing tasks."""
import argparse
import json
import os

from tasks import Task, User

DATA_FILE = "tasks.json"  # keeps tasks between separate commands


def load_users():
    """Rebuild User and Task objects from the JSON file."""
    users = {}
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE) as file:
            for name, tasks in json.load(file).items():
                user = User(name)
                for item in tasks:
                    user.add_task(Task(item["title"], item["completed"]))
                users[name] = user
    return users


def save_users(users):
    """Convert the objects to dictionaries and write them to disk."""
    data = {
        name: [{"title": t.title, "completed": t.completed} for t in user.tasks]
        for name, user in users.items()
    }
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=2)


def add_task(args):
    users = load_users()
    user = users.setdefault(args.user, User(args.user))  # create if new
    user.add_task(Task(args.title))
    save_users(users)
    print(f"Added task '{args.title}' for {args.user}.")


def complete_task(args):
    users = load_users()
    user = users.get(args.user)
    task = user.find_task(args.title) if user else None
    if task is None:
        print(f"No open task '{args.title}' found for {args.user}.")
        return
    task.complete()
    save_users(users)
    print(f"Completed task '{args.title}' for {args.user}.")


def main():
    parser = argparse.ArgumentParser(description="Simple task manager")
    commands = parser.add_subparsers(dest="command", required=True)

    # Both commands take the same two arguments
    for name, handler in (("add-task", add_task), ("complete-task", complete_task)):
        command = commands.add_parser(name)
        command.add_argument("user")
        command.add_argument("title")
        command.set_defaults(func=handler)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()