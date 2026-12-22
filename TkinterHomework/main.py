
import os
import sys
import json


def get_base_dir():
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))


def insure_save_file():
    file_path = os.path.join(get_base_dir(), "save.json")

    if not os.path.exists(file_path):
        with open(file_path, "w", encoding="utf-8") as file:
            json.dump([], file)

    return file_path


def main():
    save_file = insure_save_file()
    print("Application started.")
    print("Save file:", save_file)


if __name__ == "__main__":
    main()
