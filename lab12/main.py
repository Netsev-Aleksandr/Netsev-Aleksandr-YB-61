import json
from pathlib import Path
from typing import Any

from logic import (
    add_record,
    delete_record,
    find_records,
    set_completed,
    statistics,
)
from storage import load_records, save_records


def read_non_empty_str(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Ошибка: значение не должно быть пустым.")


def read_non_negative_int(prompt: str) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Ошибка: введите целое число.")
            continue
        if value < 0:
            print("Ошибка: число не может быть меньше нуля.")
            continue
        return value


def read_positive_int(prompt: str) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Ошибка: введите целое число.")
            continue
        if value <= 0:
            print("Ошибка: идентификатор должен быть больше нуля.")
            continue
        return value


def format_record(rec: dict[str, Any]) -> str:
    status = "Посадка выполнена" if rec["completed"] else "Не выполнена"
    return (
        f"[{rec['id']}] {rec['title']} | Категория: {rec['category']} | "
        f"Количество растений: {rec['amount']} шт. | Статус: {status}"
    )


def print_records(records: list[dict[str, Any]]) -> None:
    if not records:
        print("Нет записей.")
        return
    for rec in sorted(records, key=lambda r: r["id"]):
        print(format_record(rec))


def print_statistics(records: list[dict[str, Any]]) -> None:
    stats = statistics(records)
    print(f"Всего записей: {stats['total_count']}")
    print(f"Посадка выполнена: {stats['completed_count']}")
    print(f"Не выполнена: {stats['uncompleted_count']}")
    print(f"Общее количество растений: {stats['total_amount']} шт.")
    print("Сумма по категориям:")
    if not stats["by_category"]:
        print("  Нет категорий.")
    else:
        for cat, amount in stats["by_category"].items():
            print(f"  {cat}: {amount} шт.")


def handle_save(path: Path, records: list[dict[str, Any]]) -> bool:
    try:
        save_records(path, records)
    except OSError as exc:
        print(f"Ошибка при сохранении файла: {exc}")
        return False
    except ValueError as exc:
        print(f"Ошибка проверки данных: {exc}")
        return False
    print("Данные успешно сохранены в data.json.")
    return True


def main() -> None:
    data_path = Path(__file__).resolve().parent / "data.json"
    try:
        records = load_records(data_path)
    except FileNotFoundError:
        print("Файл data.json не найден. Работа начата с пустого списка.")
        records = []
    except UnicodeDecodeError:
        print("Ошибка: неверная кодировка файла data.json (ожидается UTF-8).")
        return
    except json.JSONDecodeError as exc:
        print(f"Ошибка: повреждённый JSON в файле data.json ({exc}).")
        return
    except ValueError as exc:
        print(f"Ошибка структуры данных в data.json: {exc}")
        return
    except OSError as exc:
        print(f"Ошибка доступа к файлу data.json: {exc}")
        return

    menu = (
        "\n--- План посадки растений ---\n"
        "1. Показать записи\n"
        "2. Добавить запись\n"
        "3. Найти записи\n"
        "4. Изменить статус\n"
        "5. Удалить запись\n"
        "6. Показать статистику\n"
        "7. Сохранить данные\n"
        "8. Выйти"
    )

    while True:
        print(menu)
        choice = input("Выберите команду (1-8): ").strip()

        if choice == "1":
            print_records(records)
        elif choice == "2":
            title = read_non_empty_str("Введите название растения: ")
            category = read_non_empty_str("Введите категорию: ")
            amount = read_non_negative_int("Введите количество растений: ")
            rec = add_record(records, title, category, amount)
            print(f"Запись добавлена с ID {rec['id']}.")
        elif choice == "3":
            query = input("Введите подстроку для поиска по названию: ").strip()
            if not query:
                print("Ошибка: поисковый запрос не должен быть пустым.")
                continue
            found = find_records(records, query)
            if not found:
                print("По вашему запросу ничего не найдено.")
            else:
                print_records(found)
        elif choice == "4":
            rec_id = read_positive_int("Введите ID записи: ")
            while True:
                status_choice = input("Установить статус (1 - выполнена, 2 - не выполнена): ").strip()
                if status_choice == "1":
                    new_status = True
                    break
                if status_choice == "2":
                    new_status = False
                    break
                print("Ошибка: введите 1 или 2.")
            if set_completed(records, rec_id, new_status):
                print("Статус записи обновлён.")
            else:
                print(f"Запись с ID {rec_id} не найдена.")
        elif choice == "5":
            rec_id = read_positive_int("Введите ID записи для удаления: ")
            if not any(rec["id"] == rec_id for rec in records):
                print(f"Запись с ID {rec_id} не найдена.")
                continue
            confirm = input("Подтвердите удаление (введите 'да'): ").strip().lower()
            if confirm == "да":
                delete_record(records, rec_id)
                print("Запись удалена.")
            else:
                print("Удаление отменено.")
        elif choice == "6":
            print_statistics(records)
        elif choice == "7":
            handle_save(data_path, records)
        elif choice == "8":
            while True:
                ans = input("Сохранить текущие данные перед выходом? (да/нет): ").strip().lower()
                if ans == "да":
                    if handle_save(data_path, records):
                        return
                    break
                if ans == "нет":
                    print("Выход без сохранения.")
                    return
                print("Пожалуйста, введите 'да' или 'нет'.")
        else:
            print("Неизвестная команда. Введите число от 1 до 8.")


if __name__ == "__main__":
    main()
