import json


class Question:
    """Represents a quiz question"""

    def __init__(self, question_id, topic, question, answer):
        """Store the id, topic, question and answer"""
        self.id = question_id
        self.topic = topic
        self.question = question
        self.answer = answer


def load_questions(path):
    """Load quiz questions from a JSON file"""
    try:
        questions = []

        with open(path, encoding="utf-8") as file:
            data = json.load(file)

        # Check if the JSON data is a list
        if not isinstance(data, list):
            return []

        for item in data:
            if not isinstance(item, dict):
                return []

            if (
                    not isinstance(item["question"], str)
                    or not isinstance(item["topic"], str)
                    or not isinstance(item["answer"], str)
            ):
                return []

            question = Question(
                item["id"],
                item["topic"],
                item["question"],
                item["answer"]
            )

            questions.append(question)

        return questions

    # Return an empty list if the file is missing or invalid
    except (FileNotFoundError, ValueError, KeyError):
        return []
