from pathlib import Path

from files_lab import export_to_csv, read_matrix, selected_sum
from table import column_sums, row_sums


def read_positive_integer(prompt: str = "Введите положительное целое число: ") -> int:
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Ошибка: введено не целое число.")
            continue
        if value <= 0:
            print("Ошибка: число должно быть больше нуля.")
            continue
        return value


def main() -> None:
    input_path = Path("matrix.txt")
    report_path = Path("report.txt")
    csv_path = Path("matrix.csv")

    try:
        matrix = read_matrix(input_path)
    except FileNotFoundError:
        print(f"Ошибка: файл '{input_path}' не найден.")
        return
    except UnicodeDecodeError:
        print(f"Ошибка: неверная кодировка файла '{input_path}' (ожидается UTF-8).")
        return
    except ValueError as exc:
        print(f"Ошибка формата данных: {exc}")
        return
    except OSError as exc:
        print(f"Ошибка файлового доступа: {exc}")
        return

    r_sums = row_sums(matrix)
    c_sums = column_sums(matrix)
    variant_res = selected_sum(matrix)

    report_lines = [
        f"Суммы строк: {' '.join(str(x) for x in r_sums)}",
        f"Суммы столбцов: {' '.join(str(x) for x in c_sums)}",
        f"Результат варианта: {variant_res}",
    ]
    report_text = "\n".join(report_lines) + "\n"

    try:
        report_path.write_text(report_text, encoding="utf-8")
        export_to_csv(matrix, csv_path)
    except OSError as exc:
        print(f"Ошибка при записи результатов: {exc}")
        return

    print("Отчёт успешно сформирован и записан в report.txt, таблица экспортирована в matrix.csv.")


if __name__ == "__main__":
    main()
