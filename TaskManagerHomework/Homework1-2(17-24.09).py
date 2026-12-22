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


def show_message(case):
    match case:
        case "add":
            print("Task added successfully.")
        case "edit":
            print("Task updated successfully.")
        case "delete":
            print("Task deleted successfully.")
        case _:
            print("Operation completed.")


def show_collection(collection):
    if not collection:
        print("Task list is empty.")
    else:
        print("\n=== TASK LIST ===")
        for i, task in enumerate(collection, 1):
            print(f"{i}. {task}")


def add_task():
    task = input("Enter a task: ").strip()

    if task:
        tasks.append(task)
        save_tasks()
        show_message("add")
    else:
        print("Task cannot be empty.")


def edit_task():
    show_collection(tasks)

    if tasks:
        try:
            number = int(input("Enter task number: "))

            if 1 <= number <= len(tasks):
                tasks[number - 1] = input("Enter new name: ").strip()

                if tasks[number - 1]:
                    save_tasks()
                    show_message("edit")
                else:
                    print("Task cannot be empty.")
                    tasks.pop(number - 1)
            else:
                print("Invalid number.")

        except ValueError:
            print("Please enter a valid number.")


def delete_task():
    show_collection(tasks)

    if tasks:
        try:
            number = int(input("Enter task number: "))

            if 1 <= number <= len(tasks):
                tasks.pop(number - 1)
                save_tasks()
                show_message("delete")
            else:
                print("Invalid number.")

        except ValueError:
            print("Please enter a valid number.")


while True:
    print("\n=== TASK MANAGER ===")
    print("1. Show tasks")
    print("2. Add task")
    print("3. Edit task")
    print("4. Delete task")
    print("5. Exit")

    choice = input("Choose an option: ")

    match choice:
        case "1":
            show_collection(tasks)
        case "2":
            add_task()
        case "3":
            edit_task()
        case "4":
            delete_task()
        case "5":
            print("Program closed.")
            break
        case _:
            print("Invalid choice.")