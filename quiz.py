import random
from history import update_wrong_count, update_topic_stats

QUIZ_SIZE = 10
WRONG_LIMIT = 5


def check_answer(user_answer, correct_answer):
    """Check if the answer is correct"""

    # Ignore differences in case, spaces, (), and std::
    user_answer = user_answer.lower().strip().replace("()", "").replace("std::", "")
    correct_answer = correct_answer.lower().strip().replace("()", "").replace("std::", "")

    return user_answer == correct_answer


def build_quiz_list(questions, wrong_counts):
    """Choose 10 questions, with priority for up to 5 wrong ones"""
    wrong_questions = []
    other_questions = []

    # Separate questions into previously wrong and other questions
    for question in questions:
        if wrong_counts.get(str(question.id), 0) > 0:
            wrong_questions.append(question)
        else:
            other_questions.append(question)

    random.shuffle(wrong_questions)
    random.shuffle(other_questions)

    # Select up to 5 previously wrong questions first
    quiz_list = wrong_questions[:WRONG_LIMIT]
    quiz_list.extend(other_questions[:QUIZ_SIZE - len(quiz_list)])
    quiz_list.extend(wrong_questions[WRONG_LIMIT:WRONG_LIMIT + QUIZ_SIZE - len(quiz_list)])

    return quiz_list


def run_quiz(questions, wrong_counts, topic_stats):
    """Ask the questions and return the score"""
    random.shuffle(questions)

    score = 0
    total_questions = len(questions)

    for question_number, question in enumerate(questions, start=1):
        print()
        print(f"Question: {question_number}/{total_questions}")
        print(f"[{question.topic}] {question.question} (q: quit, ?: don't know)")

        # Ask again if the answer is empty
        while True:
            answer = input("Your answer: ")

            if answer.strip():
                break

        # Quit the quiz without saving a score
        if answer.strip().lower() == "q":
            return None

        is_correct = check_answer(answer, question.answer)
        update_wrong_count(wrong_counts, question.id, is_correct)
        update_topic_stats(topic_stats, question.topic, is_correct)

        if is_correct:
            score += 1
            print("Correct!")
        elif answer.strip() == "?":
            print(f"Correct answer: {question.answer}")
        else:
            print(f"Wrong! Correct answer: {question.answer}")

    print(f"Score: {score}/{len(questions)}")
    return score
