"""Fibonacci рекурсивным и итеративным способами."""

from errors import InvalidInputError


def validate_for_fibonacci(n: int) -> None:
    """Проверка на корректность числа n - номера члена."""
    if not isinstance(n, int) or n < 0 or isinstance(n, bool):
        raise InvalidInputError("n должно быть неотрицательным целым числом.")


def recursive_fibonacci(n: int) -> int:
    """Рекурсивный метод."""
    validate_for_fibonacci(n)
    if n == 0:
        return 0
    if n == 1:
        return 1
    return recursive_fibonacci(n - 1) + recursive_fibonacci(n - 2)


def iterative_fibonacci(n: int) -> int:
    """Итеративный метод."""
    validate_for_fibonacci(n)
    previous2 = 0
    previous1 = 1
    for i in range(n):
        previous2, previous1 = previous1, previous1 + previous2
    return previous2
