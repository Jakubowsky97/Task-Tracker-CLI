import json
import datetime

from Task import Task

class Actions:
    class Options:
        all = "all"
        done = "done"
        todo = "todo"
        in_progress = "in-progress"

    def __init__(self):
        self._tasks = {}
        try:
            with open("src/store/tasks.json") as json_file:
                json_file = json.load(json_file)
            for task in json_file:
                self._tasks[task["id"]] = Task(task=task)
        except json.decoder.JSONDecodeError:
            pass

    def add_task(self, description):
        new_task = Task(new=True, description=description)
        task_id = new_task.task_id
        self._tasks[task_id] = new_task
        new_task.save()
        print(f"[+] Task added successfully (ID: {new_task.task_id - 1})")

    def update_task(self, id, description):
        try:
            self._tasks[id].description = description
            self._tasks[id].updated_at = f"{datetime.datetime.now():%d-%m-%Y %H:%M:%S}"
            self._tasks[id].save_by_id(id)
            print(f"[+] Task successfully updated")
        except KeyError:
            print(f"[-] Error. Task {id} does not exists")

    def delete_task(self, id):
        try:
            self._tasks[id].save_without_self(id)
            print(f"[+] Task successfully deleted")
        except KeyError:
            print(f"[-] Error. Task {id} does not exists")

    def mark_as_in_progress(self, id ):
        try:
            self._tasks[id].status = "in-progress"
            self._tasks[id].save_by_id(id)
            print(f"[+] Task successfully marked as in progress")
        except KeyError:
            print(f"[-] Error. Task {id} does not exists")

    def mark_as_done(self, id):
        try:
            self._tasks[id].status = "done"
            self._tasks[id].save_by_id(id)
            print(f"[+] Task successfully marked as done")
        except KeyError:
            print(f"[-] Error. Task {id} does not exists")

    def list_tasks(self, type=Options.all):
        if not self._tasks:
            print("[+] Your tasks list is empty")
        elif type == self.Options.all:
            print("\nYour tasks:\n")
            for index, task in self._tasks.items():
                print("=" * 50)
                print(f"Task id: {index}")
                print(f"Task: {task.description}")
                print(f"Status: {task.status}")
                print(f"Task created: {task.createdAt}")
                print(f"Task updated: {task.updatedAt}")
            print("=" * 50)
        else:
            print(f"\nYour {type} tasks:\n")
            for index, task in self._tasks.items():
                is_printd = False
                if task.status == type:
                    print("=" * 50)
                    print(f"Task id: {index}")
                    print(f"Task: {task.description}")
                    print(f"Status: {task.status}")
                    print(f"Task created: {task.createdAt}")
                    print(f"Task updated: {task.updatedAt}")
                    is_printd = True
                if is_printd:
                    print("=" * 50)

