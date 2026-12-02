import csv
from pathlib import Path


def read_matrix(path: str | Path) -> list[list[int]]:
    with open(path, "r", encoding="utf-8") as file:
        content = file.read()

    if not content:
        raise ValueError("Файл пуст.")

    if content.endswith("\r\n"):
        content = content[:-2]
    elif content.endswith("\n"):
        content = content[:-1]

    if not content:
        raise ValueError("Файл пуст.")

    lines = content.split("\n")
    header_parts = lines[0].split()
    if len(header_parts) != 2:
        raise ValueError("Строка 1: заголовок должен содержать ровно два числа.")

    try:
        rows_count = int(header_parts[0])
        cols_count = int(header_parts[1])
    except ValueError as exc:
        raise ValueError("Строка 1: размеры таблицы должны быть целыми числами.") from exc

    if rows_count <= 0 or cols_count <= 0:
        raise ValueError("Строка 1: размеры таблицы должны быть положительными.")

    if len(lines) - 1 != rows_count:
        raise ValueError(f"Ожидалось строк данных: {rows_count}, получено: {len(lines) - 1}.")

    matrix: list[list[int]] = []
    for line_idx in range(1, rows_count + 1):
        line_num = line_idx + 1
        raw_line = lines[line_idx]
        if not raw_line.strip():
            raise ValueError(f"Строка {line_num}: пустая строка не допускается.")

        parts = raw_line.split()
        if len(parts) != cols_count:
            raise ValueError(f"Строка {line_num}: ожидалось чисел {cols_count}, получено {len(parts)}.")

        row: list[int] = []
        for item in parts:
            try:
                row.append(int(item))
            except ValueError as exc:
                raise ValueError(f"Строка {line_num}: некорректное целое число '{item}'.") from exc
        matrix.append(row)

    return matrix


def selected_sum(matrix: list[list[int]]) -> int:
    if not matrix or not matrix[0]:
        return 0
    return sum(row[-1] for row in matrix)


def export_to_csv(matrix: list[list[int]], path: str | Path) -> None:
    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(matrix)
