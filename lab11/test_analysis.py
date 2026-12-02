import json
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Any

from analysis import (
    completion_counts,
    leader_completed_tasks,
    select_tasks,
    top_users,
    validate_todos,
)


def assert_raises_value_error(data: Any) -> None:
    try:
        validate_todos(data)
    except ValueError:
        pass
    else:
        assert False, "Ожидалось исключение ValueError"


def run_tests() -> None:
    sample_todos = [
        {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
        {"id": 2, "userId": 5, "title": "Циклы", "completed": False},
        {"id": 3, "userId": 10, "title": "Строки", "completed": True},
        {"id": 4, "userId": 10, "title": "Файлы", "completed": True},
        {"id": 5, "userId": 5, "title": "Списки", "completed": True},
    ]
    validate_todos(sample_todos)

    counts = completion_counts(sample_todos)
    assert counts == {5: 2, 10: 2}
    leaders = top_users(counts)
    assert leaders == [5, 10]
    leaders_tasks = leader_completed_tasks(sample_todos, leaders)
    assert [t["id"] for t in leaders_tasks] == [1, 3, 4, 5]

    assert completion_counts([]) == {}
    assert top_users({}) == []
    assert leader_completed_tasks([], []) == []

    only_false = [
        {"id": 1, "userId": 1, "title": "A", "completed": False},
        {"id": 2, "userId": 2, "title": "B", "completed": False},
    ]
    assert completion_counts(only_false) == {1: 0, 2: 0}
    assert top_users(completion_counts(only_false)) == []
    assert leader_completed_tasks(only_false, []) == []

    assert top_users({1: 3, 2: 1}) == [1]
    assert top_users({2: 4, 1: 4, 3: 2}) == [1, 2]

    assert [t["id"] for t in select_tasks(sample_todos, 5, 2)] == [5]
    assert select_tasks(sample_todos, 5, 5) == []
    assert select_tasks(sample_todos, 999, 0) == []
    assert select_tasks(only_false, 1, 0) == []

    assert_raises_value_error({"id": 1})
    assert_raises_value_error([
        {"id": 1, "userId": 1, "title": "A", "completed": True},
        {"id": 1, "userId": 2, "title": "B", "completed": False},
    ])
    assert_raises_value_error([{"id": 1, "title": "A", "completed": True}])
    assert_raises_value_error([{"id": 1, "userId": 1, "title": "A", "completed": "false"}])
    assert_raises_value_error([{"id": True, "userId": 1, "title": "A", "completed": True}])

    with TemporaryDirectory() as directory:
        path = Path(directory) / "selected.json"
        selected = select_tasks(sample_todos, 5, 2)
        with open(path, "w", encoding="utf-8") as file:
            json.dump(selected, file, ensure_ascii=False, indent=2)
        with open(path, "r", encoding="utf-8") as file:
            reloaded = json.load(file)
        assert reloaded == selected

    print("OK")


if __name__ == "__main__":
    run_tests()
