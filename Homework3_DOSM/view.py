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


def show_menu():
    print("\n=== TASK MANAGER ===")
    print("1. Show tasks")
    print("2. Add task")
    print("3. Edit task")
    print("4. Delete task")
    print("5. Exit")