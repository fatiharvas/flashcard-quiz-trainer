from questions import load_questions
from quiz import run_quiz, build_quiz_list
from history import load_history, save_result, load_wrong_counts, save_wrong_counts, load_topic_stats, save_topic_stats, \
    topic_percentages


def show_menu():
    """Display the main menu"""
    print()
    print("╭──────────────────────────────────╮")
    print("│         QUIZ APPLICATION         │")
    print("├──────────────────────────────────┤")
    print("│                                  │")
    print("│  1 ▸ Start Quiz                  │")
    print("│  2 ▸ Score History               │")
    print("│  3 ▸ Topic Stats                 │")
    print("│  4 ▸ Exit                        │")
    print("│                                  │")
    print("├──────────────────────────────────┤")


def start_quiz():
    """Start the quiz"""
    print("\nQuiz started!")

    questions = load_questions("data/questions.json")

    if not questions:
        print("\nNo questions available!")
        return

    wrong_counts, wrong_counts_corrupt = load_wrong_counts("data/wrong_counts.json")

    stats, stats_corrupt = load_topic_stats("data/topic_stats.json")

    if wrong_counts_corrupt:
        print("\nWrong counts file is corrupt; wrong counts will not be saved.")

    if stats_corrupt:
        print("\nTopic stats file is corrupt; topic stats will not be saved.")

    quiz_questions = build_quiz_list(questions, wrong_counts)

    try:
        correct = run_quiz(quiz_questions, wrong_counts, stats)

    # Handle Ctrl+C or end of input without crashing the program
    except (KeyboardInterrupt, EOFError):
        correct = None

    # Save progress even if the quiz is interrupted
    if not wrong_counts_corrupt:
        save_wrong_counts("data/wrong_counts.json", wrong_counts)

    if not stats_corrupt:
        save_topic_stats("data/topic_stats.json", stats)

    if correct is None:
        print("\nQuiz stopped!")
        return

    if not save_result("data/history.json", correct, len(quiz_questions)):
        print("\nHistory file is corrupt; result was not saved.")

    print("\nQuiz completed!")


def show_history():
    """Display the history"""
    history, is_corrupt = load_history("data/history.json")

    print()
    print("╭──────────────────────────────────╮")
    print("│          SCORE HISTORY           │")
    print("├──────────────────────────────────┤")

    if is_corrupt:
        print("│  History file is corrupt         │")
    elif not history:
        print("│  No history yet                  │")
    else:
        for record in history:
            print(f"│  {record['date']}   {record['correct']}/{record['total']}")

    print("├──────────────────────────────────┤")

    try:
        input("│  Press Enter to go back: ")
    except (KeyboardInterrupt, EOFError):
        print()

    print("╰──────────────────────────────────╯")


def show_topic_stats():
    """Display the topic stats"""
    stats, is_corrupt = load_topic_stats("data/topic_stats.json")

    print()
    print("╭──────────────────────────────────╮")
    print("│           TOPIC STATS            │")
    print("├──────────────────────────────────┤")

    if is_corrupt:
        print("│  Topic stats file is corrupt     │")
    elif not stats:
        print("│  No topic stats yet              │")
    else:
        percentages = topic_percentages(stats)

        for topic, percentage in percentages.items():
            print(f"│  {topic}: {percentage:.1f}%")

    print("├──────────────────────────────────┤")

    try:
        input("│  Press Enter to go back: ")
    except (KeyboardInterrupt, EOFError):
        print()

    print("╰──────────────────────────────────╯")


def main():
    """Run the main program loop"""
    while True:
        show_menu()

        try:
            choice = input("│  Select an option (1-4): ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break

        print("╰──────────────────────────────────╯")

        if choice == "1":
            start_quiz()

        elif choice == "2":
            show_history()

        elif choice == "3":
            show_topic_stats()

        elif choice == "4":
            print("\nGoodbye!")
            break

        else:
            print("\nInvalid choice. Please enter 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()
