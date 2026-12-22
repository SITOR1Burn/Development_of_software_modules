import json
import os

file_name = "tasks.json"

if os.path.exists(file_name):
    with open(file_name, "r", encoding="utf-8") as file:
        tasks = json.load(file)
else:
    tasks = []


def save_tasks():
    with open(file_name, "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=4)


def show_tasks():
    if not tasks:
        print("Task list is empty.")
    else:
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")


def add_task():
    task = input("Enter a task: ")
    tasks.append(task)
    save_tasks()
    print("Task added.")


def edit_task():
    show_tasks()
    if tasks:
        number = int(input("Enter task number: "))
        if 1 <= number <= len(tasks):
            tasks[number - 1] = input("Enter new name: ")
            save_tasks()
            print("Task updated.")
        else:
            print("Invalid number.")


def delete_task():
    show_tasks()
    if tasks:
        number = int(input("Enter task number: "))
        if 1 <= number <= len(tasks):
            tasks.pop(number - 1)
            save_tasks()
            print("Task deleted.")
        else:
            print("Invalid number.")


while True:
    print("\n=== TASK MANAGER ===")
    print("1. Show tasks")
    print("2. Add task")
    print("3. Edit task")
    print("4. Delete task")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        show_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        edit_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("Program closed.")
        break
    else:
        print("Invalid choice.")