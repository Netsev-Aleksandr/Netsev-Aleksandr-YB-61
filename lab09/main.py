from table import column_sums, diagonal_pattern, row_sums, transform


def read_matrix() -> list[list[int]]:
    rows_count = int(input("Введите количество строк: "))
    if rows_count <= 0:
        return []
    matrix: list[list[int]] = []
    expected_len = None
    for i in range(rows_count):
        while True:
            row = [int(x) for x in input(f"Строка {i + 1}: ").split()]
            if not row:
                print("Строка не должна быть пустой.")
                continue
            if expected_len is None:
                expected_len = len(row)
                matrix.append(row)
                break
            if len(row) == expected_len:
                matrix.append(row)
                break
            print(f"Ожидается элементов: {expected_len}")
    return matrix


def print_matrix(matrix: list[list[int]]) -> None:
    for row in matrix:
        print(" ".join(str(x) for x in row))


if __name__ == "__main__":
    matrix = read_matrix()
    print("Исходная таблица:")
    print_matrix(matrix)
    print("Суммы строк:", row_sums(matrix))
    print("Суммы столбцов:", column_sums(matrix))

    transformed = transform(matrix)
    print("Новая таблица:")
    print_matrix(transformed)

    size = int(input("Введите положительный размер узора: "))
    while size < 1:
        size = int(input("Размер должен быть >= 1: "))
    print("Диагональный узор:")
    print_matrix(diagonal_pattern(size))
