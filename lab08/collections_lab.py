def word_counts(text: str) -> dict[str, int]:
    punctuation = ".,!?;:"
    counts: dict[str, int] = {}
    for raw_word in text.lower().split():
        word = raw_word.strip(punctuation)
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts


def print_word_counts_sorted(counts: dict[str, int]) -> None:
    for word in sorted(counts):
        print(f"{word}: {counts[word]}")


def common_topics(first: list[str], second: list[str]) -> list[str]:
    return sorted(set(first) & set(second))


def all_topics(first: list[str], second: list[str]) -> list[str]:
    return sorted(set(first) | set(second))


def demo_record_and_pair() -> None:
    task = {"title": "Изучить коллекции Python", "hours": 2}
    task["hours"] = 3
    task["completed"] = False
    pair = (task["title"], task["hours"])
    title, hours = pair
    print(f"Задача: {title}, часов затрачено: {hours}, завершена: {task['completed']}")


def totals_by_category(records: list[dict]) -> dict[str, int]:
    totals: dict[str, int] = {}
    for record in records:
        category = record["category"]
        amount = record["amount"]
        totals[category] = totals.get(category, 0) + amount
    return totals


def titles_in_category(records: list[dict], category: str) -> list[str]:
    return [record["title"] for record in records if record["category"] == category]


def sorted_category_totals(records: list[dict]) -> list[tuple[str, int]]:
    totals = totals_by_category(records)
    return sorted(totals.items(), key=lambda item: (-item[1], item[0]))


if __name__ == "__main__":
    sample_text = "Python, python! SQL? Код; код: python."
    counts = word_counts(sample_text)
    print_word_counts_sorted(counts)

    student_a = ["python", "sql", "python"]
    student_b = ["sql", "git"]
    print(common_topics(student_a, student_b))
    print(all_topics(student_a, student_b))

    demo_record_and_pair()

    plant_records = [
        {"title": "Монстера деликатесная", "category": "декоративно-лиственные", "amount": 2},
        {"title": "Фикус Бенджамина", "category": "декоративно-лиственные", "amount": 3},
        {"title": "Орхидея Фаленопсис", "category": "цветущие", "amount": 4},
        {"title": "Эхеверия", "category": "суккуленты", "amount": 5},
        {"title": "Спатифиллум", "category": "цветущие", "amount": 2},
        {"title": "Замиокулькас", "category": "декоративно-лиственные", "amount": 1},
    ]

    totals = totals_by_category(plant_records)
    for category in sorted(totals):
        print(f"{category}: {totals[category]}")

    for category, total in sorted_category_totals(plant_records):
        print(f"{category}: {total}")

    user_category = input("Введите категорию: ").strip().lower()
    found_titles = titles_in_category(plant_records, user_category)
    print(found_titles)
