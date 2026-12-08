import json
import os


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "habits_data.json")


def load_habits(file_path=DATA_FILE):
    if not os.path.exists(file_path):
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, dict) and isinstance(data.get("habits"), list):
            return data["habits"]

        print("Warning: Data file format was unexpected. Starting with an empty list.")
        return []
    except (json.JSONDecodeError, OSError) as error:
        print(f"Warning: Could not load habit data ({error}). Starting with an empty list.")
        return []


def save_habits(habits, file_path=DATA_FILE):
    data = {"habits": habits}

    try:
        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
        return True
    except OSError as error:
        print(f"Error: Could not save habit data ({error}).")
        return False