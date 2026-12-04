import random
from questions import load_questions


def check_answer(user_answer, correct_answer):
    """Check if the user's answer matches the correct answer, ignoring case and extra spaces."""
    user_answer = user_answer.lower().strip()
    correct_answer = correct_answer.lower().strip()

    return user_answer == correct_answer


def run_quiz(questions):
    """Ask the questions in random order and return the number of correct answers."""
    random.shuffle(questions)

    score = 0

    for question in questions:
        print(question.question)
        answer = input("Your answer: ")

        if check_answer(answer, question.answer):
            score += 1
            print("Correct!")
        else:
            print(f"Wrong! Correct answer: {question.answer}")

    print(f"Score: {score}/{len(questions)}")
    return score


if __name__ == "__main__":
    loaded_questions = load_questions("data/questions.json")
    run_quiz(loaded_questions)
