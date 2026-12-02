import json
from pathlib import Path

from analysis import (
    completion_counts,
    leader_completed_tasks,
    select_tasks,
    top_users,
    validate_todos,
)


def read_positive_int(prompt: str) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Ошибка: введите целое число.")
            continue
        if value <= 0:
            print("Ошибка: число должно быть больше нуля.")
            continue
        return value


def read_non_negative_int(prompt: str) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Ошибка: введите целое число.")
            continue
        if value < 0:
            print("Ошибка: число должно быть неотрицательным.")
            continue
        return value


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    input_path = base_dir / "todos.json"
    leaders_path = base_dir / "leaders.json"
    selected_path = base_dir / "selected.json"

    try:
        raw_text = input_path.read_text(encoding="utf-8")
        todos = json.loads(raw_text)
        validate_todos(todos)
    except FileNotFoundError:
        print(f"Ошибка: файл '{input_path}' не найден.")
        return
    except UnicodeDecodeError:
        print(f"Ошибка: неверная кодировка файла '{input_path}' (ожидается UTF-8).")
        return
    except json.JSONDecodeError as exc:
        print(f"Ошибка разбора JSON: {exc}")
        return
    except ValueError as exc:
        print(f"Ошибка структуры данных: {exc}")
        return
    except OSError as exc:
        print(f"Ошибка файлового доступа: {exc}")
        return

    counts = completion_counts(todos)
    leaders = top_users(counts)
    leaders_tasks = leader_completed_tasks(todos, leaders)

    print("Выполненные задачи по пользователям:", counts)
    print("Лидеры:", [str(uid) for uid in leaders])
    print("ID завершённых задач лидеров:", [task["id"] for task in leaders_tasks])

    user_id = read_positive_int("Введите положительный user_id: ")
    threshold = read_non_negative_int("Введите числовой порог id (>= 0): ")
    selected = select_tasks(todos, user_id, threshold)
    print("ID отобранных задач варианта:", [task["id"] for task in selected])

    try:
        with open(leaders_path, "w", encoding="utf-8") as file:
            json.dump(leaders_tasks, file, ensure_ascii=False, indent=2)
        with open(selected_path, "w", encoding="utf-8") as file:
            json.dump(selected, file, ensure_ascii=False, indent=2)
    except OSError as exc:
        print(f"Ошибка при сохранении результатов: {exc}")
        return

    print("Результаты сохранены в leaders.json и selected.json.")


if __name__ == "__main__":
    main()
