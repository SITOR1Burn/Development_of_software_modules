from storage import save_tasks
from view import show_collection, show_message
from utils import check_confirm


def add_task(tasks):
    task = input("Enter a task: ").strip()

    if task:
        tasks.append(task)
        save_tasks(tasks)
        show_message("add")
    else:
        print("Task cannot be empty.")


def edit_task(tasks):
    show_collection(tasks)

    if tasks:
        try:
            number = int(input("Enter task number: "))

            if 1 <= number <= len(tasks):
                new_name = input("Enter new name: ").strip()

                if new_name:
                    tasks[number - 1] = new_name
                    save_tasks(tasks)
                    show_message("edit")
                else:
                    print("Task cannot be empty.")
            else:
                print("Invalid number.")

        except ValueError:
            print("Please enter a valid number.")


def delete_task(tasks):
    show_collection(tasks)

    if tasks:
        try:
            number = int(input("Enter task number: "))

            if 1 <= number <= len(tasks):
                if check_confirm():
                    tasks.pop(number - 1)
                    save_tasks(tasks)
                    show_message("delete")
            else:
                print("Invalid number.")

        except ValueError:
            print("Please enter a valid number.")