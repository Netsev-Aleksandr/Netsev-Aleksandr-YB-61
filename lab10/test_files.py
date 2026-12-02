from pathlib import Path
from tempfile import TemporaryDirectory

from files_lab import export_to_csv, read_matrix, selected_sum


def assert_raises_value_error(path: Path, expected_substring: str = "") -> None:
    try:
        read_matrix(path)
    except ValueError as exc:
        if expected_substring:
            assert expected_substring in str(exc), f"Ожидалось '{expected_substring}' в '{exc}'"
    else:
        assert False, "Ошибка не обнаружена"


def run_tests() -> None:
    with TemporaryDirectory() as directory:
        base = Path(directory)

        p_ok = base / "ok.txt"
        p_ok.write_text("1 2\n7 -1\n", encoding="utf-8")
        assert read_matrix(p_ok) == [[7, -1]]

        p_one = base / "one.txt"
        p_one.write_text("1 1\n0\n", encoding="utf-8")
        assert read_matrix(p_one) == [[0]]

        p_empty = base / "empty.txt"
        p_empty.write_text("", encoding="utf-8")
        assert_raises_value_error(p_empty)

        p_zero_header = base / "zero_header.txt"
        p_zero_header.write_text("0 3\n", encoding="utf-8")
        assert_raises_value_error(p_zero_header)

        p_short_row = base / "short_row.txt"
        p_short_row.write_text("1 2\n1\n", encoding="utf-8")
        assert_raises_value_error(p_short_row, "Строка 2")

        p_bad_cell = base / "bad_cell.txt"
        p_bad_cell.write_text("1 2\n1 x\n", encoding="utf-8")
        assert_raises_value_error(p_bad_cell, "Строка 2")

        p_extra_row = base / "extra_row.txt"
        p_extra_row.write_text("1 1\n5\n6\n", encoding="utf-8")
        assert_raises_value_error(p_extra_row)

        p_missing = base / "missing.txt"
        try:
            read_matrix(p_missing)
        except FileNotFoundError:
            pass
        else:
            assert False, "Ошибка не обнаружена"

        ctrl_matrix = [[1, -2, 3], [4, 0, -6]]
        assert selected_sum(ctrl_matrix) == -3
        assert selected_sum([[5]]) == 5
        assert selected_sum([]) == 0

        p_csv = base / "export.csv"
        export_to_csv(ctrl_matrix, p_csv)
        assert p_csv.read_text(encoding="utf-8").splitlines() == ["1,-2,3", "4,0,-6"]

    print("OK")


if __name__ == "__main__":
    run_tests()
