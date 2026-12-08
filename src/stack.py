"""Реализация стека."""

from errors import EmptyStackError
from typing import Any


class Stack:
    def __init__(self) -> None:
        """Инициализация."""
        self.elements: list[Any] = []

    def push(self, element: Any) -> None:
        """Добавление элемента в стек."""
        self.elements.append(element)

    def pop(self) -> Any:
        """Извлечение элемента из стека."""
        if not self.elements:
            raise EmptyStackError("Стек пустой.")
        return self.elements.pop()

    def peek(self) -> Any:
        """Просмотр следующего элемента стека."""
        if not self.elements:
            raise EmptyStackError("Стек пустой.")
        return self.elements[-1]

    def __len__(self) -> int:
        """Размер стека."""
        return len(self.elements)

    def __bool__(self) -> bool:
        """Проверка на пустоту стека."""
        return bool(self.elements)
