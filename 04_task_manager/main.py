import sys
import os

# Add current directory to path so we can import modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from models.task import Task
from utils.storage import save_tasks, load_tasks

def show_menu():
    print("\n--- Task Manager ---")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Complete Task")
    print("4. Exit")

def main():
    tasks = load_tasks()

    while True:
        show_menu()
        choice = input("Select an option: ").strip()

        if choice == '1':
            if not tasks:
                print("No tasks found.")
            else:
                for i, task in enumerate(tasks, 1):
                    print(f"{i}. {task}")

        elif choice == '2':
            title = input("Enter task title: ")
            desc = input("Enter task description: ")
            tasks.append(Task(title, desc))
            save_tasks(tasks)
            print("Task added!")

        elif choice == '3':
            if not tasks:
                print("No tasks to complete.")
                continue
            
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}")
            
            try:
                idx = int(input("Enter task number to complete: ")) - 1
                if 0 <= idx < len(tasks):
                    tasks[idx].mark_completed()
                    save_tasks(tasks)
                    print("Task marked as completed!")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")

        elif choice == '4':
            print("Saving and exiting...")
            save_tasks(tasks)
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
