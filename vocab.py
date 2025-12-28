import json

FILE = "data/words.json"

def load_words():
    f = open(FILE, "r")
    data = json.load(f)
    f.close()
    return data
