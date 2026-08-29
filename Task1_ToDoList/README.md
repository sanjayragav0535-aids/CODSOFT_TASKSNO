import json
import os
from datetime import datetime

class Task:
    """Represents an individual task in the To-Do list."""
    def __init__(self, task_id, title, priority="Medium", due_date="N/A", completed=False):
        self.id = task_id
        self.title = title
        self.priority = priority.capitalize()
        self.due_date = due_date
        self.completed = completed

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "priority": self.priority,
            "due_date": self.due_date,
            "completed": self.completed
        }

    @staticmethod
    from_dict(data):
        return Task(
            task_id=data["id"],
            title=data["title"],
            priority=data.get("priority", "Medium"),
            due_date=data.get("due_date", "N/A"),
            completed=data.get("completed", False)
        )


class TodoListManager:
    """Manages the list of tasks and JSON persistence."""
    def __init__(self, filename="tasks.json"):
        self.filename = filename
        self.tasks = self.load_tasks()

    def load_tasks(self):
        if not os.path.exists(self.filename):
            return []
        try:
            with open(self.filename, "r") as file:
                data = json.load(file)
                return [Task.from_dict(item) for item in data]
        except (json.JSONDecodeError, IOError):
            return []

    def save_tasks(self):
        with open(self.filename, "w") as file:
            json.dump([task.to_dict() for task in self.tasks], file, indent=4)

    def add_task(self, title, priority="Medium", due_date="N/A"):
        task_id = len(self.tasks) + 1
        new_task = Task(task_id, title, priority, due_date)
        self.tasks.append(new_task)
        self.save_tasks()
        print(f"\n[+] Task '{title}' added successfully!")

    def view_tasks(self):
        if not self.tasks:
            print("\n[!] No tasks found.")
            return

        print("\n--- YOUR TO-DO LIST ---")
        print(f"{'ID':<4} | {'Status':<10} | {'Priority':<8} | {'Due Date':<12} | {'Title'}")
        print("-" * 60)
        for task in self.tasks:
            status = "✔ Done" if task.completed else "❌ Pending"
            print(f"{task.id:<4} | {status:<10} | {task.priority:<8} | {task.due_date:<12} | {task.title}")
        print("-" * 60)

    def mark_completed(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                task.completed = True
                self.save_tasks()
                print(f"\n[+] Task ID {task_id} marked as completed!")
                return
        print("\n[!] Task ID not found.")

    def delete_task(self, task_id):
        initial_count = len(self.tasks)
        self.tasks = [task for task in self.tasks if task.id != task_id]
        
        if len(self.tasks) < initial_count:
            # Re-index remaining task IDs
            for idx, task in enumerate(self.tasks, start=1):
                task.id = idx
            self.save_tasks()
            print(f"\n[+] Task ID {task_id} deleted successfully.")
        else:
            print("\n[!] Task ID not found.")


def main():
    manager = TodoListManager()

    while True:
        print("\n=== TO-DO LIST MENU ===")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Mark Task as Completed")
        print("4. Delete Task")
        print("5. Exit")
        
        choice = input("Enter choice (1-5): ").strip()

        if choice == "1":
            manager.view_tasks()
        elif choice == "2":
            title = input("Enter task title: ").strip()
            priority = input("Enter priority (Low, Medium, High) [Default: Medium]: ").strip() or "Medium"
            due_date = input("Enter due date (YYYY-MM-DD) [Optional]: ").strip() or "N/A"
            if title:
                manager.add_task(title, priority, due_date)
            else:
                print("\n[!] Task title cannot be empty.")
        elif choice == "3":
            manager.view_tasks()
            try:
                task_id = int(input("Enter Task ID to mark complete: "))
                manager.mark_completed(task_id)
            except ValueError:
                print("\n[!] Please enter a valid numerical ID.")
        elif choice == "4":
            manager.view_tasks()
            try:
                task_id = int(input("Enter Task ID to delete: "))
                manager.delete_task(task_id)
            except ValueError:
                print("\n[!] Please enter a valid numerical ID.")
        elif choice == "5":
            print("\nExiting application. Good luck with your CodSoft internship!")
            break
        else:
            print("\n[!] Invalid choice, please choose between 1 and 5.")


if __name__ == "__main__":
    main()
