from collections_lab import (
    all_topics,
    common_topics,
    sorted_category_totals,
    titles_in_category,
    totals_by_category,
    word_counts,
)


def run_tests() -> None:
    assert word_counts("Python, python! SQL") == {"python": 2, "sql": 1}
    assert word_counts("!!!") == {}
    assert word_counts("") == {}

    t1 = ["python", "sql", "python"]
    t2 = ["sql", "git"]
    assert common_topics(t1, t2) == ["sql"]
    assert all_topics(t1, t2) == ["git", "python", "sql"]
    assert common_topics(t1, []) == []
    assert all_topics(t1, []) == ["python", "sql"]

    records = [
        {"title": "A", "category": "основное", "amount": 4},
        {"title": "B", "category": "дополнительное", "amount": 2},
        {"title": "C", "category": "основное", "amount": 3},
    ]
    records_snapshot = [record.copy() for record in records]

    assert totals_by_category(records) == {"основное": 7, "дополнительное": 2}
    assert totals_by_category([]) == {}
    assert titles_in_category(records, "основное") == ["A", "C"]
    assert titles_in_category(records, "нет") == []

    assert sorted_category_totals(records) == [("основное", 7), ("дополнительное", 2)]
    tie_records = [
        {"title": "X", "category": "бета", "amount": 5},
        {"title": "Y", "category": "альфа", "amount": 5},
    ]
    assert sorted_category_totals(tie_records) == [("альфа", 5), ("бета", 5)]

    assert records == records_snapshot
    print("OK")


if __name__ == "__main__":
    run_tests()
