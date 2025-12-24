from quiz import start_quiz
from progress import load_progress, show_progress

def show_menu():
    print("\n      LexiLearn      ")
    print("1. Start Quiz")
    print("2. View Progress")
    print("3. Exit")


def main():
    progress = load_progress()

    while True:
        show_menu()
        choice = input("Enter your choice (1/2/3): ").strip()

        if choice == "1":
            start_quiz(progress)

        elif choice == "2":
            show_progress(progress)

        elif choice == "3":
            print("Thank you for using LexiLearn. Keep learning!")
            break

        else:
            print("Invalid choice. Please enter 1, 2 or 3.")


if __name__ == "__main__":
    main()
