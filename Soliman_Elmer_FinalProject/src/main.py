"""
main.py
CLI entry point for the To-Do List project.
"""

from manager import TaskManager
from task import Task

def menu():
    print("\n--- TO-DO LIST MENU ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Mark Task Complete")
    print("5. Delete Task")
    print("6. Exit")

def main():
    manager = TaskManager()

    while True:
        menu()
        choice = input("Choose an option: ")

        if choice == "1":
            desc = input("Enter task description: ")
            due = input("Enter due date (YYYY-MM-DD or leave blank): ")
            task = Task(description=desc, due_date=due if due else None)
            manager.add_task(task)

        elif choice == "2":
            manager.list_tasks()

        elif choice == "3":
            manager.list_tasks()
            idx = int(input("Enter task number to update: "))
            desc = input("New description (leave blank to keep): ")
            due = input("New due date (leave blank to keep): ")
            manager.update_task(idx, description=desc or None, due_date=due or None)

        elif choice == "4":
            manager.list_tasks()
            idx = int(input("Enter task number to mark complete: "))
            manager.mark_complete(idx)

        elif choice == "5":
            manager.list_tasks()
            idx = int(input("Enter task number to delete: "))
            manager.delete_task(idx)

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
