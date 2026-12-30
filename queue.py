# Пункт 01. Класс Queue: основные операции очереди (FIFO).
# enqueue - добавить в конец, dequeue - удалить из начала,
# is_empty - проверка на пустоту, peek - посмотреть первый элемент.


class Queue:
    def __init__(self):
        self._items = []

    def enqueue(self, item):
        """Добавить элемент в конец очереди."""
        self._items.append(item)

    def dequeue(self):
        """Удалить и вернуть элемент из начала очереди."""
        if not self._items:
            raise IndexError("dequeue из пустой очереди")
        return self._items.pop(0)

    def is_empty(self):
        """Вернуть True, если очередь пуста."""
        return len(self._items) == 0

    def peek(self):
        """Вернуть первый элемент очереди, не удаляя его."""
        if not self._items:
            raise IndexError("peek из пустой очереди")
        return self._items[0]

    def __len__(self):
        return len(self._items)


if __name__ == "__main__":
    q = Queue()
    print(q.is_empty())          # True - очередь пуста
    q.enqueue(10)
    q.enqueue(20)
    q.enqueue(30)
    print(q.peek())              # 10 - peek видит первый элемент без удаления
    print(q.dequeue())           # 10 - вышел первым (FIFO)
    print(q.dequeue())           # 20
    print(len(q))                # 1
    q.enqueue(40)
    print(q.dequeue())           # 30
    print(q.dequeue())           # 40
    print(q.is_empty())          # True
    # Проверка ошибки на пустой очереди:
    try:
        q.dequeue()
    except IndexError as e:
        print("IndexError:", e)
