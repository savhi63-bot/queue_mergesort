# Пункт 04. Сравнение MergeSort и сортировки пузырьком
# на списках 10, 100 и 1000 элементов. Модуль timeit, лучшее время
# из 5 повторов. Результат сохраняется в график benchmark_merge.png.

import random
import timeit

import matplotlib.pyplot as plt

from bubble_sort import bubble_sort
from merge_sort import merge_sort

SIZES = [10, 100, 1000]
REPEATS = 5


def make_lists(size, repeats):
    random.seed(42)
    return [[random.randint(0, 1000) for _ in range(size)]
            for _ in range(repeats)]


def best_time(func, size):
    lists = make_lists(size, REPEATS)
    timer = timeit.Timer(lambda: func(lists[0]))
    # прогрев и измерение на списках одной и той же степени случайности:
    times = []
    for lst in lists:
        timer2 = timeit.Timer(lambda: func(lst))
        times.append(min(timer2.timeit(number=1) for _ in range(3)))
    return min(times)


def main():
    results = {"merge": [], "bubble": []}
    for size in SIZES:
        t_merge = best_time(merge_sort, size)
        t_bubble = best_time(bubble_sort, size)
        results["merge"].append(t_merge)
        results["bubble"].append(t_bubble)
        print(f"MergeSort | размер {size:>5} | лучшее время {t_merge:.6f} сек")
        print(f"Пузырёк   | размер {size:>5} | лучшее время {t_bubble:.6f} сек")
        print("-" * 50)

    fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
    ax.plot(SIZES, results["merge"], marker="o", label="MergeSort, O(n log n)")
    ax.plot(SIZES, results["bubble"], marker="s", linestyle="--",
            label="Пузырёк, O(n^2)")
    ax.set_xlabel("Размер списка, элементов")
    ax.set_ylabel("Время, сек")
    ax.set_title("MergeSort против сортировки пузырьком")
    ax.set_xticks(SIZES)
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.savefig("benchmark_merge.png", dpi=150)
    print("График сохранён в файл benchmark_merge.png")


if __name__ == "__main__":
    main()

plt.show()