import json


class Question:
    """Represents a quiz question"""
    def __init__(self, question_id, topic, question, answer):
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

        for item in data:
            question = Question(
                item["id"],
                item["topic"],
                item["question"],
                item["answer"]
            )

            questions.append(question)

        return questions

    except (FileNotFoundError, json.JSONDecodeError, KeyError):
        return []


if __name__ == "__main__":

    loaded_questions = load_questions("data/questions.json")
    print("Questions loaded", len(loaded_questions))

    for q in loaded_questions:
        print(q.topic, q.question)
