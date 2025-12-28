import random
from vocab import load_words
from progress import save_progress

def start_quiz(progress):
    words_data = load_words()

    print("\nChoose level")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    ch = input("Enter level: ").strip()

    if ch == "1":
        level = "easy"
    elif ch == "2":
        level = "medium"
    elif ch == "3":
        level = "hard"
    else:
        print("Invalid level")
        return

    words = list(words_data[level].items())
    random.shuffle(words)

    print("\nType 'q' anytime to stop the quiz")

    for word, meaning in words:
        print("\nWord:", word)
        ans = input("Meaning: ").strip().lower()

        if ans == "q":
            print("Quiz stopped by user")
            break

        progress["total"] += 1

        if ans == meaning.lower():
            print("Correct")
            progress["correct"] += 1
        else:
            print("Wrong")
            print("Correct meaning:", meaning)

    save_progress(progress)
