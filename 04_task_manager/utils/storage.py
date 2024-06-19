import json
import os
from models.task import Task

STORAGE_FILE = "tasks.json"

def save_tasks(tasks):
    """Saves a list of Task objects to a JSON file."""
    data = [task.to_dict() for task in tasks]
    with open(STORAGE_FILE, 'w') as f:
        json.dump(data, f, indent=4)

def load_tasks():
    """Loads tasks from a JSON file and returns a list of Task objects."""
    if not os.path.exists(STORAGE_FILE):
        return []
    
    try:
        with open(STORAGE_FILE, 'r') as f:
            data = json.load(f)
        return [Task.from_dict(item) for item in data]
    except (json.JSONDecodeError, KeyError):
        print("Warning: Could not parse tasks file. Starting fresh.")
        return []
