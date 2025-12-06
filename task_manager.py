import json
import random
from datetime import datetime
from task import Task


class TaskManager:
    def __init__(self, file_name="tasks.json"):
        self.file_name = file_name
        self.tasks = []
        self.load_from_file()

    def load_from_file(self):
        try:
            with open(self.file_name, "r") as file:
                data = json.load(file)

                for item in data:
                    task = Task(item["id"], item["title"],
                                item["description"], item["created_at"])
                    self.tasks.append(task)

        except FileNotFoundError:
            self.save_to_file()
            print ("not yet file")

        except json.JSONDecodeError:
            print("Error: JSON file corrupted.")
            self.tasks = []
            self.save_to_file()

    def save_to_file(self):
        data = [task.to_dict() for task in self.tasks]
        with open(self.file_name, "w") as file:
            json.dump(data, file, indent=4)

    def add_task(self, title, description):
        task_id = random.randint(1000, 9999)
        created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        task = Task(task_id, title, description, created_at)
        self.tasks.append(task)
        print("\nTask added successfully!")

    def view_tasks(self):
        if not self.tasks:
            print("\nNo tasks available!")
            return

        print("\n==== All Tasks ====")
        for i, task in enumerate(self.tasks, start=1):
            print(f"\nTask {i}")
            print(f"ID: {task.id}")
            print(f"Title: {task.title}")
            print(f"Description: {task.description}")
            print(f"Created At: {task.created_at}")

    def update_task(self, index, new_title, new_description):
        try:
            task = self.tasks[index]
            task.title = new_title
            task.description = new_description
            print("\nTask updated successfully!")
        except IndexError:
            print("Invalid task number!")

    def delete_task(self, index):
        try:
            removed = self.tasks.pop(index)
            print(f"\nTask '{removed.title}' deleted.")
        except IndexError:
            print("Invalid task number!")
