import argparse
import json
import os

from lib.models import Task, User

FILE_NAME = "tasks.json"


# Read all the saved tasks
def load_tasks():
    if not os.path.exists(FILE_NAME):
        return {}

    with open(FILE_NAME, "r") as file:
        return json.load(file)


# Turn saved data into a User object
def get_user(data, name):
    user = User(name)

    for item in data.get(name, []):
        task = Task(item["title"])
        task.completed = item["completed"]
        user.add_task(task)

    return user


# Save one user's tasks to the file
def save_user(data, user):
    data[user.name] = []

    for task in user.tasks:
        data[user.name].append({"title": task.title, "completed": task.completed})

    with open(FILE_NAME, "w") as file:
        json.dump(data, file)


def main():
    # Set up the two commands
    parser = argparse.ArgumentParser(description="Simple task manager")
    commands = parser.add_subparsers(dest="command", required=True)

    for command in ["add-task", "complete-task"]:
        command_parser = commands.add_parser(command)
        command_parser.add_argument("user")
        command_parser.add_argument("title")

    args = parser.parse_args()

    data = load_tasks()
    user = get_user(data, args.user)

    if args.command == "add-task":
        user.add_task(Task(args.title))
        save_user(data, user)
        print("Task added:", args.title)

    elif args.command == "complete-task":
        if user.complete_task(args.title):
            save_user(data, user)
            print("Task completed:", args.title)
        else:
            print("Task not found:", args.title)


if __name__ == "__main__":
    main()