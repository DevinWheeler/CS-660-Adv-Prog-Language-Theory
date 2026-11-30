"""
Devin Wheeler
11/8/2026
Benchmark quick sort, merge sort, and heap sort on integer lists.
"""

import argparse
import random
import time
import tracemalloc
from collections.abc import Callable
from dataclasses import dataclass

SortFunction = Callable[[list[int]], list[int]]


def quick_sort(values: list[int]) -> list[int]:
    """in-place 3-way quicksort, returns a sorted copy."""
    data = values.copy()
    if len(data) < 2:
        return data
    stack = [(0, len(data) - 1)]
    while stack:
        low, high = stack.pop()
        while low < high:
            pivot = data[(low + high) // 2]
            lt, i, gt = low, low, high
            while i <= gt:
                if data[i] < pivot:
                    data[lt], data[i] = data[i], data[lt]
                    lt += 1
                    i += 1
                elif data[i] > pivot:
                    data[i], data[gt] = data[gt], data[i]
                    gt -= 1
                else:
                    i += 1
            # Process the smaller part first to use less stack memory.
            if lt - low < high - gt:
                if gt + 1 < high:
                    stack.append((gt + 1, high))
                high = lt - 1
            else:
                if low < lt - 1:
                    stack.append((low, lt - 1))
                low = gt + 1
    return data


def merge_sort(values: list[int]) -> list[int]:
    """Bottom-up merge sort, returns a sorted copy."""
    data = values.copy()
    size = len(data)
    buffer = [0] * size
    width = 1
    while width < size:
        for start in range(0, size, 2 * width):
            mid = min(start + width, size)
            end = min(start + 2 * width, size)
            left, right, write = start, mid, start
            while left < mid and right < end:
                if data[left] <= data[right]:
                    buffer[write] = data[left]
                    left += 1
                else:
                    buffer[write] = data[right]
                    right += 1
                write += 1
            while left < mid:
                buffer[write] = data[left]
                left += 1
                write += 1
            while right < end:
                buffer[write] = data[right]
                right += 1
                write += 1
        data, buffer = buffer, data
        width *= 2
    return data


def heap_sort(values: list[int]) -> list[int]:
    """In-place heap sort, returns a sorted copy."""
    data = values.copy()
    n = len(data)

    def sift_down(root: int, end: int) -> None:
        while 2 * root + 1 < end:
            child = 2 * root + 1
            if child + 1 < end and data[child] < data[child + 1]:
                child += 1
            if data[root] >= data[child]:
                break
            data[root], data[child] = data[child], data[root]
            root = child

    for start in range(n // 2 - 1, -1, -1):
        sift_down(start, n)
    for end in range(n - 1, 0, -1):
        data[0], data[end] = data[end], data[0]
        sift_down(0, end)
    return data


@dataclass
class BenchmarkResult:
    algorithm: str
    size: int
    iterations: int
    average_ms: float
    peak_mb: float


def benchmark(sort_function: SortFunction, input_list: list[int], iterations: int = 3) -> BenchmarkResult:
    """
    Benchmark the sorting algorithms.
    I originally measured time and memory together, but tracemalloc
    slowed down the sorting process and affected the results.
    To fix this, I measure execution time first without tracemalloc.
    Then I run the sort again with tracemalloc to measure memory usage.
    """
    if iterations < 1:
        raise ValueError("iterations must be at least 1")
    expected = sorted(input_list)
    durations = []
    for _ in range(iterations):
        trial_input = input_list.copy()
        start = time.perf_counter()
        output = sort_function(trial_input)
        duration_ms = (time.perf_counter() - start) * 1000
        if output != expected:
            raise ValueError(f"{sort_function.__name__} did not sort correctly")
        durations.append(duration_ms)

    trial_input = input_list.copy()
    tracemalloc.start()
    tracemalloc.reset_peak()
    output = sort_function(trial_input)
    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    if output != expected:
        raise ValueError(f"{sort_function.__name__} did not sort correctly")
    return BenchmarkResult(sort_function.__name__, len(input_list), iterations, sum(durations) / iterations, peak_bytes / (1024 ** 2))


def main() -> None:
    parser = argparse.ArgumentParser(description="Benchmark Python sorting algorithms")
    parser.add_argument("--size", type=int, default=100000)
    parser.add_argument("--iterations", type=int, default=3)
    parser.add_argument("--seed", type=int, default=42) # The seed is so that you can change the random input or reuse the same values for testing. Ive learned that being able to reproduce the same random input is very useful for debugging and testing.
    args = parser.parse_args()
    if args.size < 0:
        parser.error("--size must be nonnegative")
    if args.iterations < 1:
        parser.error("--iterations must be at least 1")

    rng = random.Random(args.seed)
    sample = [rng.randint(0, 1000000) for _ in range(args.size)]
    results = [benchmark(func, sample, args.iterations) for func in (quick_sort, merge_sort, heap_sort)]
    
    print(f"Input: {args.size:,} integers | {args.iterations} timed runs per sort | seed {args.seed}")
    print("Memory: peak Python-tracked allocations during a separate run (MiB)")
    print(f"{'Algorithm':<15} {'Avg time (ms)':>15} {'Peak (MiB)':>13} {'<400 ms?':>11} {'<50 MiB?':>11}")
    for r in results:
        print(f"{r.algorithm:<15} {r.average_ms:>15.2f} {r.peak_mb:>13.2f} "
              f"{('YES' if r.average_ms < 400 else 'NO'):>11} "
              f"{('YES' if r.peak_mb < 50 else 'NO'):>11}")
if __name__ == "__main__":
    main()
