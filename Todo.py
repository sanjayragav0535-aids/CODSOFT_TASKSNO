import json
import os
from datetime import datetime


class Task:
    """Represents an individual task in the To-Do list."""

    def __init__(
        self,
        task_id: int,
        title: str,
        priority: str = "Medium",
        due_date: str = "N/A",
        completed: bool = False,
    ):
        self.id = task_id
        self.title = title
        self.priority = priority.capitalize()
        self.due_date = due_date
        self.completed = completed

    def mark_complete(self):
        """Marks the task as completed."""
        self.completed = True

    def to_dict(self) -> dict:
        """Converts task object to a dictionary for JSON storage."""
        return {
            "id": self.id,
            "title": self.title,
            "priority": self.priority,
            "due_date": self.due_date,
            "completed": self.completed,
        }

    @staticmethod
    from_dict(data: dict):
        """Creates a Task instance from a dictionary."""
        return Task(
            task_id=data["id"],
            title=data["title"],
            priority=data["priority"],
            due_date=data["due_date"],
            completed=data["completed"],
        )


class TodoListManager:
    """Manages collection of tasks and handles file persistence."""

    def __init__(self, filename: str = "todo_list.json"):
        self.filename = filename
        self.tasks: list[Task] = []
        self.load_tasks()

    def load_tasks(self):
        """Loads tasks from a local JSON file."""
        if not os.path.exists(self.filename):
            return

        try:
            with open(self.filename, "r") as file:
                data = json.load(file)
                self.tasks = [Task.from_dict(item) for item in data]
        except (json.JSONDecodeError, OSError) as e:
            print(f"⚠️ Error loading tasks: {e}. Starting with an empty list.")

    def save_tasks(self):
        """Saves current tasks to the JSON file."""
        try:
            with open(self.filename, "w") as file:
                json.dump(
                    [task.to_dict() for task in self.tasks], file, indent=4
                )
        except OSError as e:
            print(f"⚠️ Error saving tasks: {e}")

    def add_task(self, title: str, priority: str, due_date: str):
        """Adds a new task to the list."""
        next_id = max([t.id for t in self.tasks], default=0) + 1
        new_task = Task(
            task_id=next_id,
            title=title,
            priority=priority,
            due_date=due_date,
        )
        self.tasks.append(new_task)
        self.save_tasks()
        print(f"\n✅ Task '{title}' added successfully!")

    def list_tasks(self, filter_status: str = "all"):
        """Displays all tasks formatted in a clean view."""
        if not self.tasks:
            print("\n📭 No tasks found.")
            return

        print("\n" + "=" * 65)
        print(
            f"{'ID':<4} | {'Status':<10} | {'Priority':<8} | {'Due Date':<12} | {'Title'}"
        )
        print("=" * 65)

        for task in self.tasks:
            if filter_status == "pending" and task.completed:
                continue
            if filter_status == "completed" and not task.completed:
                continue

            status_str = "Done" if task.completed else "Pending"
            print(
                f"{task.id:<4} | {status_str:<10} | {task.priority:<8} | {task.due_date:<12} | {task.title}"
            )

        print("=" * 65)

    def mark_task_complete(self, task_id: int):
        """Finds a task by ID and marks it as completed."""
        task = next((t for t in self.tasks if t.id == task_id), None)
        if task:
            if task.completed:
                print(f"\nℹ️ Task #{task_id} is already marked as complete.")
            else:
                task.mark_complete()
                self.save_tasks()
                print(f"\n🎉 Task #{task_id} marked as complete!")
        else:
            print(f"\n❌ Task with ID {task_id} not found.")

    def delete_task(self, task_id: int):
        """Deletes a task by ID."""
        task = next((t for t in self.tasks if t.id == task_id), None)
        if task:
            self.tasks.remove(task)
            self.save_tasks()
            print(f"\n🗑️ Task #{task_id} deleted successfully.")
        else:
            print(f"\n❌ Task with ID {task_id} not found.")


def main():
    manager = TodoListManager()

    while True:
        print("\n--- 📋 INTERNSHIP TO-DO LIST MANAGER ---")
        print("1. View All Tasks")
        print("2. Add New Task")
        print("3. Mark Task as Complete")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ").strip()

        if choice == "1":
            manager.list_tasks()

        elif choice == "2":
            title = input("Enter task title: ").strip()
            if not title:
                print("❌ Task title cannot be empty.")
                continue

            priority = (
                input("Enter priority (Low / Medium / High) [Medium]: ")
                .strip()
                or "Medium"
            )
            due_date = (
                input("Enter due date (YYYY-MM-DD) [Optional]: ").strip()
                or "N/A"
            )

            manager.add_task(
                title=title, priority=priority, due_date=due_date
            )

        elif choice == "3":
            try:
                task_id = int(input("Enter Task ID to mark as complete: "))
                manager.mark_task_complete(task_id)
            except ValueError:
                print("❌ Invalid input. Please enter a numerical Task ID.")

        elif choice == "4":
            try:
                task_id = int(input("Enter Task ID to delete: "))
                manager.delete_task(task_id)
            except ValueError:
                print("❌ Invalid input. Please enter a numerical Task ID.")

        elif choice == "5":
            print("\n👋 Goodbye! Good luck with your internship.")
            break
        else:
            print("❌ Invalid selection. Please choose an option from 1 to 5.")


if __name__ == "__main__":
    main()
