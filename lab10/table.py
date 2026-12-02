def row_sums(matrix: list[list[int]]) -> list[int]:
    if not matrix:
        return []
    return [sum(row) for row in matrix]


def column_sums(matrix: list[list[int]]) -> list[int]:
    if not matrix:
        return []
    cols = len(matrix[0])
    return [sum(row[col] for row in matrix) for col in range(cols)]
