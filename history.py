import json
from datetime import datetime


def load_json(path, expected_type, empty_value):
    """Load JSON data and report whether the file is malformed"""
    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)

    # Return an empty value if the file does not exist yet
    except FileNotFoundError:
        return empty_value, False

    # Handle invalid JSON data
    except ValueError:
        return empty_value, True

    if not isinstance(data, expected_type):
        return empty_value, True

    return data, False


def is_valid_history(history):
    """Check if the history is valid"""
    for record in history:
        if not isinstance(record, dict):
            return False

        if (
                "date" not in record
                or "correct" not in record
                or "total" not in record
        ):
            return False

    return True


def is_valid_wrong_count(counts):
    """Check if the wrong count is valid"""
    for count in counts.values():
        if not isinstance(count, int):
            return False

    return True


def is_valid_topic_stats(stats):
    """Check if the topic stats are valid"""
    for topic_data in stats.values():
        if not isinstance(topic_data, dict):
            return False

        if "correct" not in topic_data or "total" not in topic_data:
            return False

        if (
                not isinstance(topic_data["correct"], int)
                or not isinstance(topic_data["total"], int)
        ):
            return False

    return True


def load_history(path):
    """Load old quiz results from a JSON file"""
    history, is_corrupt = load_json(path, list, [])

    if is_corrupt:
        return history, True

    if not is_valid_history(history):
        return [], True

    return history, False


def load_wrong_counts(path):
    """Load wrong counts from a JSON file"""
    counts, is_corrupt = load_json(path, dict, {})

    if is_corrupt:
        return counts, True

    if not is_valid_wrong_count(counts):
        return {}, True

    return counts, False


def save_wrong_counts(path, counts):
    """Save wrong counts to a JSON file"""
    with open(path, "w", encoding="utf-8") as file:
        json.dump(counts, file, indent=4, ensure_ascii=False)


def update_wrong_count(counts, question_id, is_correct):
    """Update the wrong count of a question"""

    # Convert the question ID to a string for JSON keys
    question_id = str(question_id)

    current_count = counts.get(question_id, 0)

    # Decrease the count without going below 0
    if is_correct:
        counts[question_id] = max(0, current_count - 1)
    else:
        # Increase the count without going above 3
        counts[question_id] = min(3, current_count + 1)

    return counts


def load_topic_stats(path):
    """Load topic statistics from a JSON file"""
    stats, is_corrupt = load_json(path, dict, {})

    if is_corrupt:
        return stats, True

    if not is_valid_topic_stats(stats):
        return {}, True

    return stats, False


def save_topic_stats(path, stats):
    """Save topic statistics to a JSON file"""
    with open(path, "w", encoding="utf-8") as file:
        json.dump(stats, file, indent=4, ensure_ascii=False)


def update_topic_stats(stats, topic, is_correct):
    """Update topic statistics of a topic"""
    if topic not in stats:
        stats[topic] = {
            "correct": 0,
            "total": 0
        }

    stats[topic]["total"] += 1

    if is_correct:
        stats[topic]["correct"] += 1

    return stats


def topic_percentages(stats):
    """Calculate correct answer percentages for each topic"""
    percentages = {}

    for topic, data in stats.items():
        total = data["total"]
        correct = data["correct"]

        # Avoid division by zero
        if total == 0:
            percentages[topic] = 0
        else:
            percentages[topic] = (correct / total) * 100

    return percentages


def save_result(path, correct, total):
    """Add a new quiz result to the history file"""
    history, is_corrupt = load_history(path)

    # Do not overwrite a corrupted history file
    if is_corrupt:
        return False

    result = {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "correct": correct,
        "total": total
    }

    history.append(result)

    with open(path, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4, ensure_ascii=False)

    return True
