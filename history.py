import json
from datetime import datetime


def load_history(path):
    """Load old quiz results from a JSON file"""
    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)

    except (FileNotFoundError, json.JSONDecodeError):
        return []


def load_wrong_counts(path):
    """Load wrong counts from a JSON file"""
    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)

    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def save_wrong_counts(path, counts):
    """Save wrong counts to a JSON file"""
    with open(path, "w", encoding="utf-8") as file:
        json.dump(counts, file, indent=4, ensure_ascii=False)


def update_wrong_count(counts, question_id, is_correct):
    """Update the wrong count of a question"""
    question_id = str(question_id)

    current_count = counts.get(question_id, 0)

    if is_correct:
        counts[question_id] = max(0, current_count - 1)
    else:
        counts[question_id] = min(3, current_count + 1)

    return counts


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
