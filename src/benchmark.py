"""Benchmark с отчётом CSV"""

import time
import csv
from typing import Callable, Any
from sorting import bubble_sort, quick_sort
from generators import random_generator


def measure_time(
    sort_function: Callable[[list[int | float]], list[int | float]], data: list[Any]
) -> float:
    """Функция замера времени."""
    times: list[float] = []
    repeats = 5
    for i in range(repeats):
        elements = data.copy()
        start_time = time.perf_counter()
        sort_function(elements)
        end_time = time.perf_counter()
        times.append(end_time - start_time)
    return sum(times) / repeats


def run_benchmark() -> None:
    """Запуск Benchmark и формирование отчёта."""
    sizes: list[int] = [100, 1000, 10000]
    repeats = 5
    results: list[dict[str, Any]] = []
    sorting_functions: list[
        tuple[str, Callable[[list[int | float]], list[int | float]]]
    ] = [("Bubble sort", bubble_sort), ("Quick sort", quick_sort)]
    for size in sizes:
        data = random_generator(size, seed=3)
        for name, sort_function in sorting_functions:
            average_time = measure_time(sort_function, data)
            results.append(
                {
                    "algorithm": name,
                    "size": size,
                    "repeats": repeats,
                    "average_time": average_time,
                }
            )
    with open("benchmark_results.csv", "w", newline="", encoding="utf-8") as file:
        fieldnames: list[str] = ["algorithm", "size", "repeats", "average_time"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)


if __name__ == "__main__":
    run_benchmark()
