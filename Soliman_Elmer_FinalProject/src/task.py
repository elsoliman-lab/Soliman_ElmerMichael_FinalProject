"""
task.py
Defines the Task class for the To-Do List project.
"""

class Task:
    def __init__(self, description, due_date=None, completed=False):
        self.description = description
        self.due_date = due_date
        self.completed = completed

    def mark_complete(self):
        self.completed = True

    def to_dict(self):
        return {
            "description": self.description,
            "due_date": self.due_date,
            "completed": self.completed
        }

    @staticmethod
    def from_dict(data):
        return Task(
            description=data["description"],
            due_date=data.get("due_date"),
            completed=data.get("completed", False)
        )

    def __str__(self):
        status = "✔️ Done" if self.completed else "⏳ Pending"
        return f"{self.description} | Due: {self.due_date or 'N/A'} | Status: {status}"
