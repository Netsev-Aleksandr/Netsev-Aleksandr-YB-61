from table import column_sums, diagonal_pattern, row_sums, transform


def run_tests() -> None:
    m1 = [[1, 2, 3], [4, 5, 6]]
    assert row_sums(m1) == [6, 15]
    assert column_sums(m1) == [5, 7, 9]

    m2 = [[7]]
    assert row_sums(m2) == [7]
    assert column_sums(m2) == [7]
    assert diagonal_pattern(1) == [[0]]

    m3 = [[1], [-1], [0]]
    assert row_sums(m3) == [1, -1, 0]
    assert column_sums(m3) == [0]

    assert row_sums([]) == []
    assert column_sums([]) == []
    assert transform([]) == []

    ctrl = [[-2, 0, 3], [4, -5, 6]]
    expected = [[-1, 0, 3], [2, -5, 3]]
    result = transform(ctrl)
    assert result == expected

    result[0][0] = 999
    assert ctrl == [[-2, 0, 3], [4, -5, 6]]

    print("OK")


if __name__ == "__main__":
    run_tests()
