# Пункт 02. Моделирование обработки задач через очередь.
# У каждой задачи есть длительность; очередь обрабатывает их по
# порядку прихода (FIFO) и для каждой выводит время завершения.
# Время завершения задачи = время завершения предыдущей + её длительность.

from queue import Queue


def process_tasks(tasks):
    """Обработать список задач (имя, длительность) через очередь.

    Возвращает список кортежей (имя, длительность, время завершения).
    """
    q = Queue()
    for task in tasks:
        q.enqueue(task)

    current_time = 0.0
    schedule = []
    while not q.is_empty():
        name, duration = q.dequeue()
        current_time += duration
        schedule.append((name, duration, current_time))
    return schedule


if __name__ == "__main__":
    tasks = [
        ("Задача A", 3.0),
        ("Задача B", 1.5),
        ("Задача C", 2.0),
        ("Задача D", 4.5),
    ]
    print("Обработка задач в порядке прихода (FIFO):")
    print(f"{'Задача':<10}{'Длительность':>14}{'Завершение':>12}")
    for name, duration, finish in process_tasks(tasks):
        print(f"{name:<10}{duration:>12.1f}{finish:>12.1f}")

    # Сумма длительностей должна совпасть с последним временем завершения
    total = sum(d for _, d in tasks)
    print(f"Проверка: последнее завершение {finish} == сумма длительностей {total}")
