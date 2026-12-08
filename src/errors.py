"""Исключения."""


class InvalidInputError(Exception):
    """Ошибка некорректных входных данных."""

    pass


class EmptyStackError(Exception):
    """Ошибка пустого стека."""

    pass
