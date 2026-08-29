import json
import os

class Task:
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
    def from_dict(data):
        return Task(
            task_id=data["id"],
            title=data["title"],
            priority=data.get("priority", "Medium"),
            due_date=data.get("due_date", "N/A"),
            completed=data.get("completed", False)
        )

class TodoList:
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
        except (json.JSONDecodeError, KeyError):
            return []

    def save_tasks(self):
        with open(self.filename, "w") as file:
            json.dump([task.to_dict() for task in self.tasks], file, indent=4)

    def add_task(self, title, priority, due_date):
        task_id = len(self.tasks) + 1
        new_task = Task(task_id, title, priority, due_date)
        self.tasks.append(new_task)
        self.save_tasks()
        print(f"\n[+] Task '{title}' added successfully!")

    def display_tasks(self):
        if not self.tasks:
            print("\n[!] No tasks found.")
            return
        print("\n--- YOUR TO-DO LIST ---")
        for task in self.tasks:
            status = "✔ Done" if task.completed else "❌ Pending"
            print(f"[{task.id}] {task.title} | Priority: {task.priority} | Due: {task.due_date} | Status: {status}")

    def mark_complete(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                task.completed = True
                self.save_tasks()
                print(f"\n[+] Task [{task_id}] marked as completed!")
                return
        print("\n[!] Task ID not found.")

def main():
    todo = TodoList()
    while True:
        print("\n=== TO-DO LIST MANAGER ===")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Mark Task Complete")
        print("4. Exit")
        choice = input("Enter choice (1-4): ").strip()
        
        if choice == "1":
            todo.display_tasks()
        elif choice == "2":
            title = input("Task Title: ")
            priority = input("Priority (Low/Medium/High): ")
            due_date = input("Due Date (YYYY-MM-DD): ")
            todo.add_task(title, priority, due_date)
        elif choice == "3":
            try:
                task_id = int(input("Enter Task ID to mark complete: "))
                todo.mark_complete(task_id)
            except ValueError:
                print("Please enter a valid number.")
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
