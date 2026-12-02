def factorial(number: int) -> int:
    if number == 0:
        return 1
    return number * factorial(number - 1)


def factorial_traced(number: int) -> int:
    print(f"Вызов: factorial({number})")
    if number == 0:
        print("Возврат: 1")
        return 1
    res = number * factorial_traced(number - 1)
    print(f"Возврат: {res}")
    return res


def factorial_iterative(number: int) -> int:
    result = 1
    for i in range(1, number + 1):
        result *= i
    return result


if __name__ == "__main__":
    assert factorial(0) == 1
    assert factorial(5) == 120

    factorial_traced(3)

    for n in range(21):
        assert factorial(n) == factorial_iterative(n)
    print("OK")
