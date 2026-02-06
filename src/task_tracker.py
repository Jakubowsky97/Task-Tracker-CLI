import json
import os
import sys

from task_actions import Actions


def main():
    if not os.path.isdir("src/store"):
        os.mkdir("src/store")

    if not os.path.isfile("src/store/tasks.json"):
        with open("src/store/tasks.json", "w") as file:
            json.dump([], file)

    actions = Actions()
    args = sys.argv[1:]
    args_len = len(args)
    if not args:
        print("Use: tt [command]")
        return

    command = args[0]

    match command:
        case "add":
            if args_len > 1:
                description = " ".join(args[1:])
                actions.add_task(description)
            else:
                print("[-] Excepted description as third argument")
        case "update":
            if args_len > 2:
                id = int(args[1:][0])
                description = " ".join(sys.argv[3:])
                actions.update_task(id, description)
            else:
                print("[-] Excepted id of task as third argument and new description as fourth argument")
        case "delete":
            if args_len > 1:
                id = int(args[1:][0])
                actions.delete_task(id)
            else:
                print("[-] Excepted id of task as third argument")
        case "mark-as-in-progress":
            if args_len > 1:
                id = int(args[1:][0])
                actions.mark_as_in_progress(id)
            else:
                print("[-] Excepted id of task as third argument")
        case "mark-as-done":
            if args_len > 1:
                id = int(args[1:][0])
                actions.mark_as_done(id)
            else:
                print("[-] Excepted id of task as third argument")
        case "list":
            if args_len > 1:
                type = " ".join(args[1:])
                actions.list_tasks(type)
            else:
                print("[-] Excepted status type as third argument")

if __name__ == "__main__":
    main()