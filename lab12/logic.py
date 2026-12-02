from typing import Any


def validate_records(records: Any) -> None:
    if type(records) is not list:
        raise ValueError("Корень JSON должен быть списком.")

    seen_ids: set[int] = set()
    for index, record in enumerate(records):
        if type(record) is not dict:
            raise ValueError(f"Запись {index}: ожидается словарь.")

        for key in ("id", "title", "category", "amount", "completed"):
            if key not in record:
                raise ValueError(f"Запись {index}: отсутствует обязательный ключ '{key}'.")

        rec_id = record["id"]
        if type(rec_id) is not int or rec_id <= 0:
            raise ValueError(f"Запись {index}: поле 'id' должно быть положительным целым числом.")
        if rec_id in seen_ids:
            raise ValueError(f"Запись {index}: повторяющийся 'id' ({rec_id}).")
        seen_ids.add(rec_id)

        title = record["title"]
        if type(title) is not str or not title.strip():
            raise ValueError(f"Запись {index}: поле 'title' должно быть непустой строкой.")

        category = record["category"]
        if type(category) is not str or not category.strip():
            raise ValueError(f"Запись {index}: поле 'category' должно быть непустой строкой.")

        amount = record["amount"]
        if type(amount) is not int or amount < 0:
            raise ValueError(f"Запись {index}: поле 'amount' должно быть целым неотрицательным числом.")

        completed = record["completed"]
        if type(completed) is not bool:
            raise ValueError(f"Запись {index}: поле 'completed' должно быть логическим значением.")


def add_record(records: list[dict[str, Any]], title: str, category: str, amount: int) -> dict[str, Any]:
    clean_title = title.strip()
    clean_category = category.strip()
    if not clean_title:
        raise ValueError("Название не должно быть пустым.")
    if not clean_category:
        raise ValueError("Категория не должна быть пустой.")
    if type(amount) is not int or amount < 0:
        raise ValueError("Количество должно быть целым неотрицательным числом.")

    next_id = max((rec["id"] for rec in records), default=0) + 1
    new_record = {
        "id": next_id,
        "title": clean_title,
        "category": clean_category,
        "amount": amount,
        "completed": False,
    }
    records.append(new_record)
    return new_record


def find_records(records: list[dict[str, Any]], query: str) -> list[dict[str, Any]]:
    clean_query = query.strip().lower()
    if not clean_query:
        raise ValueError("Поисковый запрос не должен быть пустым.")
    return [
        rec
        for rec in sorted(records, key=lambda r: r["id"])
        if clean_query in rec["title"].lower()
    ]


def set_completed(records: list[dict[str, Any]], record_id: int, completed: bool) -> bool:
    for rec in records:
        if rec["id"] == record_id:
            rec["completed"] = completed
            return True
    return False


def delete_record(records: list[dict[str, Any]], record_id: int) -> bool:
    for index, rec in enumerate(records):
        if rec["id"] == record_id:
            records.pop(index)
            return True
    return False


def statistics(records: list[dict[str, Any]]) -> dict[str, Any]:
    total_count = len(records)
    completed_count = sum(1 for rec in records if rec["completed"])
    uncompleted_count = total_count - completed_count
    total_amount = sum(rec["amount"] for rec in records)

    raw_categories: dict[str, int] = {}
    for rec in records:
        cat = rec["category"].strip()
        raw_categories[cat] = raw_categories.get(cat, 0) + rec["amount"]

    by_category = {cat: raw_categories[cat] for cat in sorted(raw_categories)}
    return {
        "total_count": total_count,
        "completed_count": completed_count,
        "uncompleted_count": uncompleted_count,
        "total_amount": total_amount,
        "by_category": by_category,
    }
