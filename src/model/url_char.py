import json
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]

JSON_PATH = ROOT_DIR / "src" / "model" / "special_characters.json"

with open(JSON_PATH, "r", encoding="utf-8") as file:
    url_characters = json.load(file)