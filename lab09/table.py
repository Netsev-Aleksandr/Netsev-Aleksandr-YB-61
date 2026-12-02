def row_sums(matrix: list[list[int]]) -> list[int]:
    if not matrix:
        return []
    return [sum(row) for row in matrix]


def column_sums(matrix: list[list[int]]) -> list[int]:
    if not matrix:
        return []
    cols = len(matrix[0])
    return [sum(row[col] for row in matrix) for col in range(cols)]


def diagonal_pattern(size: int) -> list[list[int]]:
    result: list[list[int]] = []
    for row in range(size):
        current_row: list[int] = []
        for column in range(size):
            if row == column:
                current_row.append(0)
            elif row < column:
                current_row.append(1)
            else:
                current_row.append(2)
        result.append(current_row)
    return result


def transform(matrix: list[list[int]]) -> list[list[int]]:
    if not matrix:
        return []
    return [
        [val // 2 if val % 2 == 0 else val for val in row]
        for row in matrix
    ]
