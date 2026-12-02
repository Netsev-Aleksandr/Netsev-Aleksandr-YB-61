import json
import socket
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen


def fetch_profile(login: str) -> dict[str, Any]:
    if not login.strip():
        raise ValueError("Логин не должен быть пустым")
    url = "https://github.com" + quote(login.strip(), safe="")
    request = Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "python-course-lab11",
        },
    )
    with urlopen(request, timeout=10) as response:
        data = json.loads(response.read().decode("utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("login"), str):
        raise ValueError("Ответ не похож на профиль пользователя")
    return data


def load_sample_profile(path: Path) -> dict[str, Any]:
    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)
    if not isinstance(data, dict) or not isinstance(data.get("login"), str):
        raise ValueError("Локальный файл не похож на профиль пользователя")
    return data


def print_profile(data: dict[str, Any], source: str) -> None:
    print(f"Источник: {source}")
    print(f"Логин: {data.get('login')}")
    print(f"ID: {data.get('id')}")
    print(f"Имя: {data.get('name')}")


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    output = base_dir / "profile.json"
    sample_path = base_dir / "profile_sample.json"

    print("Выберите источник профиля:")
    print("1 - Сеть (GitHub API)")
    print("2 - Локальный пример (profile_sample.json)")
    choice = input("Ваш выбор (1 или 2): ").strip()

    try:
        if choice == "1":
            login = input("Логин GitHub (например, octocat): ")
            data = fetch_profile(login)
            source = "сеть (GitHub API)"
        elif choice == "2":
            data = load_sample_profile(sample_path)
            source = "учебные локальные данные"
        else:
            print("Некорректный выбор источника.")
            return

        print_profile(data, source)
        with open(output, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)
        print(f"Профиль сохранён: {data['login']}")
    except HTTPError as error:
        print(f"Сервер вернул HTTP {error.code}")
    except (URLError, TimeoutError, socket.timeout):
        print("Не удалось получить ответ по сети")
    except FileNotFoundError:
        print("Локальный файл примера не найден")
    except (ValueError, UnicodeError) as error:
        print(f"Ошибка данных: {error}")
    except OSError as error:
        print(f"Ошибка доступа: {error}")


if __name__ == "__main__":
    main()
