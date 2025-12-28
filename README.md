# LexiLearn 📘

LexiLearn is a Python-based command-line application designed to help users improve vocabulary through interactive quizzes.

The project focuses on clean structure and modular design rather than complex libraries.

## Features
- Menu-driven command-line interface
- Quiz-based vocabulary learning
- Supports multilingual vocabulary (French → English)
- Difficulty levels: Easy, Medium, Hard
- Progress tracking across sessions using JSON files
- Option to exit the quiz at any time

## Project Structure
- `main.py` – Handles application flow and menu
- `quiz.py` – Contains quiz logic
- `vocab.py` – Loads vocabulary data
- `progress.py` – Manages progress storage and display
- `data/words.json` – Vocabulary dataset
- `data/progress.json` – User progress data

## How It Works
- Vocabulary is stored externally in a JSON file.
- The quiz logic is independent of the vocabulary data.
- Users are shown a word and asked to enter its English meaning.
- Progress is saved automatically after each quiz session.