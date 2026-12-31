from quiz import check_answer, build_quiz_list
from questions import Question
from history import update_wrong_count


def test_check_answer():
    """Test the answer checking rules"""
    assert check_answer("append", "append")
    assert check_answer("APPEND", "append")
    assert check_answer(" append ", "append")
    assert check_answer("len()", "len")
    assert check_answer("std::sort", "sort")
    assert not check_answer("pop", "append")


def test_build_quiz_list():
    """Test the quiz question selection rules"""
    questions = []

    for question_id in range(1, 21):
        questions.append(Question(question_id, "Topic", "Question", "Answer"))

    wrong_counts = {}

    # Mark the first 8 questions as previously wrong
    for question_id in range(1, 9):
        wrong_counts[str(question_id)] = 1

    quiz_list = build_quiz_list(questions, wrong_counts)

    ids = set()
    wrong_total = 0

    for question in quiz_list:
        ids.add(question.id)

        if question.id <= 8:
            wrong_total += 1

    assert len(quiz_list) == 10
    assert len(ids) == 10
    assert wrong_total == 5


def test_update_wrong_count():
    """Test the wrong count limits"""
    counts = {}

    update_wrong_count(counts, 1, False)
    assert counts["1"] == 1

    # Test that the wrong count does not exceed 3
    for attempt in range(3):
        update_wrong_count(counts, 1, False)

    assert counts["1"] == 3

    update_wrong_count(counts, 1, True)
    assert counts["1"] == 2

    for attempt in range(3):
        update_wrong_count(counts, 1, True)

    assert counts["1"] == 0


if __name__ == "__main__":
    test_check_answer()
    test_build_quiz_list()
    test_update_wrong_count()
    print("All tests passed")
