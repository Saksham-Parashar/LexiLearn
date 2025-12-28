import json

FILE = "data/progress.json"

def load_progress():
    try:
        f = open(FILE, "r")
        data = json.load(f)
        f.close()
        return data
    except:
        return {"total": 0, "correct": 0}

def save_progress(data):
    f = open(FILE, "w")
    json.dump(data, f, indent=4)
    f.close()

def show_progress(data):
    print("\n--- Your Progress ---")
    print("Questions attempted:", data["total"])
    print("Correct answers:", data["correct"])

    if data["total"] > 0:
        acc = (data["correct"] / data["total"]) * 100
        print("Accuracy:", round(acc, 2), "%")
