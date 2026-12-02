from pathlib import Path
from tempfile import TemporaryDirectory

from storage import load_records, save_records


def run_tests() -> None:
    with TemporaryDirectory() as directory:
        base = Path(directory)
        file_path = base / "data.json"

        sample = [
            {"id": 1, "title": "Лаванда", "category": "многолетники", "amount": 5, "completed": False},
            {"id": 2, "title": "Мята", "category": "пряные травы", "amount": 3, "completed": True},
        ]

        save_records(file_path, sample)
        loaded = load_records(file_path)
        assert loaded == sample

        bad_path = base / "corrupted.json"
        bad_path.write_text('[{"id": 1, "title": "A"}]', encoding="utf-8")
        try:
            load_records(bad_path)
        except ValueError:
            pass
        else:
            assert False, "Ожидалось исключение ValueError"

    print("OK")


if __name__ == "__main__":
    run_tests()
