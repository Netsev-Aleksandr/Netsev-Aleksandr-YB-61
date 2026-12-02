from typing import Any

from logic import (
    add_record,
    delete_record,
    find_records,
    set_completed,
    statistics,
    validate_records,
)


def assert_invalid(data: Any) -> None:
    try:
        validate_records(data)
    except ValueError:
        pass
    else:
        assert False, "Ожидалось исключение ValueError"


def run_tests() -> None:
    empty: list[dict[str, Any]] = []
    assert statistics(empty) == {
        "total_count": 0,
        "completed_count": 0,
        "uncompleted_count": 0,
        "total_amount": 0,
        "by_category": {},
    }

    records: list[dict[str, Any]] = []
    r1 = add_record(records, "  Роза  ", " кустарники ", 4)
    r2 = add_record(records, "Роза", "многолетники", 2)
    assert r1["id"] == 1
    assert r1["title"] == "Роза"
    assert r1["category"] == "кустарники"
    assert r1["completed"] is False
    assert r2["id"] == 2

    assert set_completed(records, 2, True) is True
    assert set_completed(records, 999, True) is False

    stats = statistics(records)
    assert stats == {
        "total_count": 2,
        "completed_count": 1,
        "uncompleted_count": 1,
        "total_amount": 6,
        "by_category": {"кустарники": 4, "многолетники": 2},
    }

    snapshot = [rec.copy() for rec in records]
    found = find_records(records, "рОз")
    assert len(found) == 2
    assert find_records(records, "кактус") == []
    assert records == snapshot

    assert delete_record(records, 1) is True
    assert delete_record(records, 1) is False
    r3 = add_record(records, "Мята", "пряные травы", 5)
    assert r3["id"] == 3
    assert [rec["id"] for rec in records] == [2, 3]

    assert_invalid({"id": 1})
    assert_invalid([
        {"id": 1, "title": "A", "category": "C", "amount": 1, "completed": True},
        {"id": 1, "title": "B", "category": "C", "amount": 2, "completed": False},
    ])
    assert_invalid([{"id": True, "title": "A", "category": "C", "amount": 1, "completed": True}])
    assert_invalid([{"id": 1, "title": " ", "category": "C", "amount": 1, "completed": True}])
    assert_invalid([{"id": 1, "title": "A", "category": "C", "amount": True, "completed": True}])
    assert_invalid([{"id": 1, "title": "A", "category": "C", "amount": -1, "completed": True}])
    assert_invalid([{"id": 1, "title": "A", "category": "C", "amount": 1, "completed": "false"}])

    print("OK")


if __name__ == "__main__":
    run_tests()
