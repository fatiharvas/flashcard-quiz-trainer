from questions import load_questions
from quiz import run_quiz


def show_menu():
    """Display the menu"""
    print()
    print("    ╔══════════════════════════════════╗")
    print("    ║          QUIZ APPLICATION        ║")
    print("    ╠══════════════════════════════════╣")
    print("    ║                                  ║")
    print("    ║       [1]  Start Quiz            ║")
    print("    ║       [2]  Exit                  ║")
    print("    ║                                  ║")
    print("    ╚══════════════════════════════════╝")
    print()


def start_quiz():
    """Start the quiz"""
    print("\nQuiz started!")

    questions = load_questions("data/questions.json")
    run_quiz(questions)

    print("\nQuiz completed!")


def main():
    """Run the main program loop."""
    while True:
        show_menu()
        choice = input("Select an option: ").strip()

        if choice == "1":
            start_quiz()

        elif choice == "2":
            print("\nGoodbye!")
            break

        else:
            print("\nInvalid choice. Please enter 1 or 2.")


if __name__ == "__main__":
    main()
