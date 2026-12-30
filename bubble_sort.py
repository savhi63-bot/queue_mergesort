# Вспомогательный файл: сортировка пузырьком (O(n^2)).
# Используется бенчмарком benchmark_merge.py для сравнения.


def bubble_sort(items):
    """Отсортировать список пузырьком и вернуть новый список."""
    result = list(items)
    n = len(result)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:              # ранний выход: список уже отсортирован
            break
    return result
