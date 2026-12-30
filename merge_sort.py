# Пункт 03. Сортировка слиянием (MergeSort).
# Разделяй и властвуй: список делится пополам, каждая половина
# сортируется рекурсивно, затем два отсортированных списка сливаются.
# Сложность O(n log n) на любых входных данных, глубина рекурсии O(log n).


def merge_sort(items):
    """Отсортировать список слиянием и вернуть новый список."""
    if len(items) <= 1:
        return list(items)

    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])
    return _merge(left, right)


def _merge(left, right):
    """Слить два отсортированных списка в один."""
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:      # <= сохраняет стабильность сортировки
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])          # доливаем остатки
    result.extend(right[j:])
    return result


if __name__ == "__main__":
    data = [38, 27, 43, 3, 9, 82, 10]
    print("Исходный список:", data)
    print("Отсортированный:", merge_sort(data))
    print("Проверка:", merge_sort(data) == sorted(data))

    print(merge_sort([]))            # [] - пустой список
    print(merge_sort([5]))           # [5] - один элемент
    print(merge_sort([2, 2, 2]))     # равные элементы сохраняют порядок

    import random
    random.seed(42)
    big = [random.randint(0, 100) for _ in range(1000)]
    print("Сверка на случайном списке:", merge_sort(big) == sorted(big))
