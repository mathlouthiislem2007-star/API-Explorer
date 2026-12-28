
import json
import os

FILE_PATH = "data/apis.json"


def save_apis(apis):
    try:
        os.makedirs("data", exist_ok=True)

        with open(FILE_PATH, "w", encoding="utf-8") as file:
            json.dump(
                apis,
                file,
                indent=4,
                ensure_ascii=False
            )

        return True

    except OSError as error:
        print("Erreur de sauvegarde :", error)
        return False


def load_apis():
    try:
        if not os.path.exists(FILE_PATH):
            return []

        with open(FILE_PATH, "r", encoding="utf-8") as file:
            return json.load(file)

    except (OSError, json.JSONDecodeError) as error:
        print("Erreur de lecture :", error)
        return []
