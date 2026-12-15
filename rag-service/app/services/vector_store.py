
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
STORAGE_FILE = BASE_DIR / "data" / "embeddings.json"


def save_embeddings(records: list[dict]) -> None:
    """
    Save portfolio chunks and their embeddings to JSON.
    """

    STORAGE_FILE.parent.mkdir(parents=True, exist_ok=True)

    with STORAGE_FILE.open("w", encoding="utf-8") as file:
        json.dump(records, file, ensure_ascii=False)


def load_embeddings() -> list[dict]:
    """
    Load stored portfolio embeddings.
    """

    if not STORAGE_FILE.exists():
        return []

    with STORAGE_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)
