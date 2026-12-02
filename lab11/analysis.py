from typing import Any


def validate_todos(data: Any) -> None:
    if type(data) is not list:
        raise ValueError("Корень данных должен быть списком.")

    seen_ids: set[int] = set()
    for index, item in enumerate(data):
        if type(item) is not dict:
            raise ValueError(f"Запись {index}: элемент должен быть словарём.")

        for key in ("id", "userId", "title", "completed"):
            if key not in item:
                raise ValueError(f"Запись {index}: отсутствует обязательный ключ '{key}'.")

        item_id = item["id"]
        if type(item_id) is not int or item_id <= 0:
            raise ValueError(f"Запись {index}: поле 'id' должно быть положительным целым числом.")
        if item_id in seen_ids:
            raise ValueError(f"Запись {index}: дублирующееся значение 'id' ({item_id}).")
        seen_ids.add(item_id)

        user_id = item["userId"]
        if type(user_id) is not int or user_id <= 0:
            raise ValueError(f"Запись {index}: поле 'userId' должно быть положительным целым числом.")

        title = item["title"]
        if type(title) is not str or not title.strip():
            raise ValueError(f"Запись {index}: поле 'title' должно быть непустой строкой.")

        completed = item["completed"]
        if type(completed) is not bool:
            raise ValueError(f"Запись {index}: поле 'completed' должно быть логическим значением.")


def completion_counts(todos: list[dict[str, Any]]) -> dict[int, int]:
    counts: dict[int, int] = {}
    for task in todos:
        user_id = task["userId"]
        if user_id not in counts:
            counts[user_id] = 0
        if task["completed"]:
            counts[user_id] += 1
    return counts


def top_users(counts: dict[int, int]) -> list[int]:
    if not counts:
        return []
    max_completed = max(counts.values())
    if max_completed <= 0:
        return []
    return sorted(user_id for user_id, count in counts.items() if count == max_completed)


def leader_completed_tasks(todos: list[dict[str, Any]], leaders: list[int]) -> list[dict[str, Any]]:
    leaders_set = set(leaders)
    return [task for task in todos if task["userId"] in leaders_set and task["completed"]]


def select_tasks(
    todos: list[dict[str, Any]],
    user_id: int,
    parameter: int | None = None,
) -> list[dict[str, Any]]:
    if parameter is None:
        raise ValueError("Для варианта 11 требуется числовой порог.")
    return [
        task
        for task in todos
        if task["userId"] == user_id and task["completed"] and task["id"] > parameter
    ]
