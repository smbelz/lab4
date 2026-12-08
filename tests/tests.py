"""Тесты."""

import unittest

from errors import InvalidInputError, EmptyStackError
from sorting import bubble_sort, quick_sort
from stack import Stack
from generators import (
    random_generator,
    sorted_generator,
    reversed_generator,
    almost_sorted_generator,
    with_duplicates_generator,
)
from fibonacci import recursive_fibonacci, iterative_fibonacci


class TestSorting(unittest.TestCase):
    """Тесты для сортировок."""

    def test_empty_list(self) -> None:
        """Сортировка пустого списка."""
        self.assertEqual(bubble_sort([]), [])
        self.assertEqual(quick_sort([]), [])

    def test_one_elem_list(self) -> None:
        """Сортировка списка, состоящего из 1 элемента."""
        self.assertEqual(bubble_sort([1]), [1])
        self.assertEqual(quick_sort([1]), [1])

    def test_sorted_list(self) -> None:
        """Сортировка уже отсортированного списка."""
        self.assertEqual(bubble_sort([1, 2, 3, 4, 5]), [1, 2, 3, 4, 5])
        self.assertEqual(quick_sort([1, 2, 3, 4, 5]), [1, 2, 3, 4, 5])

    def test_reversed_sorted_list(self) -> None:
        """Сортировка обратно отсортированного списка."""
        self.assertEqual(bubble_sort([5, 4, 3, 2, 1]), [1, 2, 3, 4, 5])
        self.assertEqual(quick_sort([5, 4, 3, 2, 1]), [1, 2, 3, 4, 5])

    def test_list_with_negative_nums(self) -> None:
        """Сортировка списка с отрицательными числами."""
        self.assertEqual(bubble_sort([-1, -3, -6, -4]), [-6, -4, -3, -1])
        self.assertEqual(quick_sort([-1, -3, -6, -4]), [-6, -4, -3, -1])

    def test_list_with_duplicate(self) -> None:
        """Сортировка списка с дубликатами."""
        self.assertEqual(
            bubble_sort([0, 4, 2, 3, 1, 2, 1, 3, 2, 2, 2]),
            [0, 1, 1, 2, 2, 2, 2, 2, 3, 3, 4],
        )
        self.assertEqual(
            quick_sort([0, 4, 2, 3, 1, 2, 1, 3, 2, 2, 2]),
            [0, 1, 1, 2, 2, 2, 2, 2, 3, 3, 4],
        )

    def test_str_instead_of_list(self) -> None:
        """Проверка на исключение при передаче строки вместо списка."""
        with self.assertRaises(InvalidInputError):
            bubble_sort("list")
        with self.assertRaises(InvalidInputError):
            quick_sort("list")

    def test_str_instead_of_int_value(self) -> None:
        """Проверка на исключение при передаче строки вместо элемента списка."""
        with self.assertRaises(InvalidInputError):
            bubble_sort([0, "1", 2, 3])
        with self.assertRaises(InvalidInputError):
            quick_sort([0, "1", 2, 3])


class TestStack(unittest.TestCase):
    """Тесты для стека."""

    def test_empty_stack(self) -> None:
        """Создание стека."""
        stack = Stack()
        self.assertEqual(len(stack), 0)
        self.assertFalse(stack)

    def test_push(self) -> None:
        """Добавление элемента в стек."""
        stack = Stack()
        stack.push(1)
        self.assertEqual(len(stack), 1)
        self.assertTrue(stack)

    def test_pop(self) -> None:
        """Извлечение элемента из стека."""
        stack = Stack()
        stack.push(1)
        stack.push(2)
        self.assertEqual(stack.pop(), 2)
        self.assertEqual(stack.pop(), 1)
        self.assertEqual(len(stack), 0)

    def test_pop_empty_stack(self) -> None:
        """Извлечение элемента из пустого стека."""
        stack = Stack()
        with self.assertRaises(EmptyStackError):
            stack.pop()

    def test_peek(self) -> None:
        """Просмотр следующего элемента стека."""
        stack = Stack()
        stack.push(1)
        stack.push(2)
        self.assertEqual(stack.peek(), 2)
        self.assertEqual(len(stack), 2)

    def test_peek_empty_stack(self) -> None:
        """Просмотр следующего элемента пустого стека."""
        stack = Stack()
        with self.assertRaises(EmptyStackError):
            stack.peek()


class TestGenerators(unittest.TestCase):
    """Тесты для генераторов."""

    def test_random_generator(self) -> None:
        """Генератор случайного набора."""
        self.assertEqual(random_generator(10, 2), random_generator(10, 2))

    def test_sorted_generator(self) -> None:
        """Генератор отсортированного набора."""
        self.assertEqual(sorted_generator(10), sorted(random_generator(10)))

    def test_reversed_sorted_generator(self) -> None:
        """Генератор обратно отсортированного набора."""
        self.assertEqual(
            reversed_generator(10), sorted(random_generator(10), reverse=True)
        )

    def test_almost_sorted_generator(self) -> None:
        """Генератор почти отсортированного набора."""
        self.assertEqual(
            sorted(almost_sorted_generator(100, 2)), sorted(random_generator(100, 2))
        )

    def test_with_duplicates_generator(self) -> None:
        """Генератор с большим количеством дубликатов."""
        self.assertEqual(
            with_duplicates_generator(10, 2), with_duplicates_generator(10, 2)
        )

    def test_invalid_size(self) -> None:
        """Проверка на исключение при неверном размере для генератора."""
        with self.assertRaises(InvalidInputError):
            random_generator(-1)


class TestFibonacci(unittest.TestCase):
    """Тесты для Fibonacci."""

    def test_fibonacci(self) -> None:
        """Сравнение результатов Fibonacci для рекурсивного и итеративного методов."""
        for n in range(10):
            self.assertEqual(recursive_fibonacci(n), iterative_fibonacci(n))

    def test_negative(self) -> None:
        """Проверка на исключение при отрицательном n для Fibonacci."""
        with self.assertRaises(InvalidInputError):
            recursive_fibonacci(-1)
        with self.assertRaises(InvalidInputError):
            iterative_fibonacci(-1)
