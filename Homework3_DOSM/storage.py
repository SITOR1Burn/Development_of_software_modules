import json
import os

file_name = "tasks.json"


def load_tasks():
    if os.path.exists(file_name):
        with open(file_name, "r", encoding="utf-8") as file:
            return json.load(file)
    return []


def save_tasks(tasks):
    with open(file_name, "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=4)