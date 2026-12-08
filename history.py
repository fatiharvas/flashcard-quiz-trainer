import json
from datetime import datetime


def load_history(path):
    """Load old quiz results from a JSON file"""
    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        return []


def save_result(path, correct, total):
    """Add a new quiz result to the history file"""
    history = load_history(path)

    result = {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "correct": correct,
        "total": total
    }

    history.append(result)

    with open(path, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4, ensure_ascii=False)
