
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
CACHE_FILE = BASE_DIR / "data" / "response_cache.json"


def normalize_question(question: str) -> str:
    return " ".join(question.lower().strip().split())


def get_cached_answer(question: str):
    if not CACHE_FILE.exists():
        return None

    with CACHE_FILE.open("r", encoding="utf-8") as file:
        cache = json.load(file)

    return cache.get(normalize_question(question))


def save_cached_answer(question: str, answer: str):
    CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)

    if CACHE_FILE.exists():
        with CACHE_FILE.open("r", encoding="utf-8") as file:
            cache = json.load(file)
    else:
        cache = {}

    cache[normalize_question(question)] = answer

    with CACHE_FILE.open("w", encoding="utf-8") as file:
        json.dump(cache, file, ensure_ascii=False, indent=4)
