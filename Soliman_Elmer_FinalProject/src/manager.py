"""
manager.py
Defines the TaskManager class for handling tasks.
"""

import json
import os
from task import Task

class TaskManager:
    def __init__(self, filepath="data/tasks.json"):
        self.filepath = filepath
        self.tasks = []
        self.load_tasks()

    def add_task(self, task):
        self.tasks.append(task)
        self.save_tasks()

    def list_tasks(self):
        if not self.tasks:
            print("No tasks available.")
        for idx, task in enumerate(self.tasks, start=1):
            print(f"{idx}. {task}")

    def update_task(self, index, description=None, due_date=None):
        try:
            task = self.tasks[index - 1]
            if description:
                task.description = description
            if due_date:
                task.due_date = due_date
            self.save_tasks()
        except IndexError:
            print("Invalid task number.")

    def delete_task(self, index):
        try:
            self.tasks.pop(index - 1)
            self.save_tasks()
        except IndexError:
            print("Invalid task number.")

    def mark_complete(self, index):
        try:
            self.tasks[index - 1].mark_complete()
            self.save_tasks()
        except IndexError:
            print("Invalid task number.")

    def save_tasks(self):
        os.makedirs(os.path.dirname(self.filepath), exist_ok=True)
        with open(self.filepath, "w") as f:
            json.dump([task.to_dict() for task in self.tasks], f, indent=4)

    def load_tasks(self):
        if os.path.exists(self.filepath):
            with open(self.filepath, "r") as f:
                data = json.load(f)
                self.tasks = [Task.from_dict(item) for item in data]
