from storage import load_tasks
from view import show_collection, show_menu
from core import add_task, edit_task, delete_task

tasks = load_tasks()

while True:
    show_menu()

    choice = input("Choose an option: ")

    match choice:
        case "1":
            show_collection(tasks)
        case "2":
            add_task(tasks)
        case "3":
            edit_task(tasks)
        case "4":
            delete_task(tasks)
        case "5":
            print("Program closed.")
            break
        case _:
            print("Invalid choice.")