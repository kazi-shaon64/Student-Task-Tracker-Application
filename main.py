
from task_manager import TaskManager

def main():
    manager = TaskManager()

    while True:
        print("\n===== Student Task Tracker =====")
        print("1. Add New Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("\nEnter choice: ")

        if choice == "1":
            title = input("Task Title: ")
            description = input("Description: ")
            manager.add_task(title, description)

        elif choice == "2":
            manager.view_tasks()

        elif choice == "3":
            manager.view_tasks()
            index = int(input("\nEnter task number to update: ")) - 1
            new_title = input("New Title: ")
            new_description = input("New Description: ")
            manager.update_task(index, new_title, new_description)

        elif choice == "4":
            manager.view_tasks()
            index = int(input("\nEnter task number to delete: ")) - 1
            manager.delete_task(index)

        elif choice == "5":
            manager.save_to_file()
            print("\nTasks saved. Exiting program...")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
