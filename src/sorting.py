"""Сортировки.
Реализованы:
Bubble Sort: О(n^2)
Quick Sort: О(nlogn)
"""

from errors import InvalidInputError


def validate_for_sorting(arr: list[int | float]) -> None:
    """Проверка списка и каждого элемента в нём на корректность."""
    if not isinstance(arr, list):
        raise InvalidInputError("arr должно быть списком.")
    for element in arr:
        if (
            not isinstance(element, int)
            and not isinstance(element, float)
            or isinstance(element, bool)
        ):
            raise InvalidInputError("Элементы внутри arr должны быть числами.")


def bubble_sort(arr: list[int | float]) -> list[int | float]:
    """Bubble Sort. Изменяет исходный список."""
    validate_for_sorting(arr)
    len_arr = len(arr)
    for i in range(len_arr - 1):
        for j in range(len_arr - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def quick_sort(arr: list[int | float]) -> list[int | float]:
    """Quick Sort. Возвращает новый отсортированный список.
    Внутри я запускаю другую функцию sort(arr), чтобы проверять список на корректность 1 раз."""
    validate_for_sorting(arr)

    def sort(arr: list[int | float]) -> list[int | float]:
        """Основная функция Quick Sort."""
        len_arr = len(arr)
        if len_arr <= 1:
            return arr
        support_element = arr[len_arr // 2]
        left_part = [x for x in arr if x < support_element]
        middle_part = [x for x in arr if x == support_element]
        right_part = [x for x in arr if x > support_element]
        return sort(left_part) + middle_part + sort(right_part)

    return sort(arr)
