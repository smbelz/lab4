"""Генераторы."""

import random

from errors import InvalidInputError


def validate_size(size: int) -> None:
    """Проверка значения размера набора."""
    if not isinstance(size, int) or size < 0 or isinstance(size, bool):
        raise InvalidInputError("size должно быть целым неотрицательным числом.")


def random_generator(size: int, seed: int = 1) -> list[int]:
    """Генератор набора случайных значений."""
    validate_size(size)
    random.seed(seed)
    return [random.randint(-1000, 1000) for i in range(size)]


def sorted_generator(size: int, seed: int = 1) -> list[int]:
    """Генератор набора сортированных значений."""
    validate_size(size)
    data = random_generator(size, seed)
    return sorted(data)


def reversed_generator(size: int, seed: int = 1) -> list[int]:
    """Генератор набора обратно сортированных значений."""
    validate_size(size)
    data = random_generator(size, seed)
    return sorted(data, reverse=True)


def almost_sorted_generator(size: int, seed: int = 1) -> list[int]:
    """Генератор набора почти сортированных значений."""
    validate_size(size)
    data = sorted(random_generator(size, seed))
    if size > 1:
        num_of_changes = max(size // 100, 1)
    else:
        num_of_changes = 0
    random.seed(seed)
    for i in range(num_of_changes):
        index1 = random.randint(0, size - 1)
        index2 = random.randint(0, size - 1)
        data[index1], data[index2] = data[index2], data[index1]
    return data


def with_duplicates_generator(size: int, seed: int = 1) -> list[int]:
    """Генератор набора с большим количеством дубликатов."""
    validate_size(size)
    random.seed(seed)
    return [random.randint(0, 5) for i in range(size)]
