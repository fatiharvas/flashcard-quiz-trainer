import random
from questions import load_questions


def run_quiz(questions):
    random.shuffle(questions)

    for question in questions:
        print(question.question)
        answer = input("Your answer: ")


if __name__ == "__main__":
    loaded_questions = load_questions("data/questions.json")
    run_quiz(loaded_questions)
