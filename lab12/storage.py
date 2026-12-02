import json
from pathlib import Path
from typing import Any

from logic import validate_records


def load_records(path: str | Path) -> list[dict[str, Any]]:
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(f"Файл '{file_path.name}' не найден.")

    raw_text = file_path.read_text(encoding="utf-8")
    data = json.loads(raw_text)
    validate_records(data)
    return data


def save_records(path: str | Path, records: list[dict[str, Any]]) -> None:
    validate_records(records)
    file_path = Path(path)
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(records, file, ensure_ascii=False, indent=2)
