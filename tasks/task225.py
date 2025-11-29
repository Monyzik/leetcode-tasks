# 225. Implement Stack using Queues

from typing import TypeVar


class Node:
    def __init__(self, value, _next, _previous) -> None:
        """
        Инициализация элемента двусвязного списка
        :param value: значение элемента
        :param _next: следующий элемент стека
        :param _previous: предыдущий элемент стека
        """
        self.value = value
        self.next: Node | None = _next
        self.previous: Node | None = _previous

    def __str__(self) -> str:
        return str(self.value)

    def __repr__(self) -> str:
        return f"next = {self.next}, previous = {self.previous}, value = {self.value}"


T = TypeVar('T')


class LinkedList:
    def __init__(self, *args) -> None:
        """
        Инициализация стека, если на входе есть args, то заполняем ими стек
        :param args: Аргументы которые заполняют стек
        """
        self.start: Node | None = None
        self.end: Node | None = None
        self.len = 0
        if args:
            self.start = self.end = Node(args[0], None, None)
            self.len = len(args)
            for i in range(1, len(args)):
                tmp: Node = Node(args[i], None, self.end)
                self.end.next = tmp
                self.end = tmp

    def __len__(self) -> int:
        return self.len

    def __str__(self) -> str:
        if self.start is None:
            return ""
        current: Node | None = self.start
        result: list[str] = [str(self.start.value)]
        while current.next:
            current = current.next
            result.append(str(current.value))
        return ' '.join(result)

    def __repr__(self) -> str:
        return self.__str__()

    def __eq__(self, other: "LinkedList") -> bool:
        return self.__str__() == other.__str__()

    def push_back(self, item: T) -> None:
        """
        Добавляет элемент в конец списка
        :param item: значение добавленного элемента
        :return: Ничего не возвращает
        """
        tmp: Node = Node(item, None, self.end)
        if self.end:
            self.end.next = tmp
        else:
            self.start = tmp
        self.end = tmp
        self.len += 1

    def push_front(self, item: T) -> None:
        """
        Добавляет элемент в начало списка
        :param item: значение добавленного элемента
        :return: Ничего не возвращает
        """
        tmp: Node = Node(item, self.start, None)
        if self.start:
            self.start.previous = tmp
        else:
            self.end = tmp
        self.start = tmp
        self.len += 1

    def pop_back(self) -> T:
        """
        Удаление элемента из конца списка.
        :return: Возвращает удаленный элемент.
        """
        ans = self.end.value
        self.end = self.end.previous
        if self.end is not None:
            self.end.next = None
        else:
            self.start = None
        self.len -= 1
        return ans

    def pop_front(self) -> T:
        """
        Удаление элемента из начала списка.
        :return: Возвращает удаленный элемент.
        """
        ans = self.start.value
        self.start = self.start.next
        if self.start is not None:
            self.start.previous = None
        else:
            self.end = None
        self.len -= 1
        return ans

    def back(self) -> T:
        """
        Берет последний элемент списка.
        :return: Возвращает последний элемент списка.
        """
        return self.end.value

    def front(self) -> T:
        """
        :return: Возвращает элемент из начала списка
        """
        return self.start.value

    def is_empty(self) -> bool:
        """
        :return: Возвращает пустой ли список.
        """
        return self.__len__() == 0

    def empty(self) -> bool:
        """
        :return: Возвращает пустой ли список.
        """
        return self.__len__() == 0


class MyStack(LinkedList):
    def __init__(self, *args):
        self.minimum_list = LinkedList()
        for item in args:
            if self.minimum_list.is_empty() or self.minimum_list.back() > item:
                self.minimum_list.push_back(item)
            else:
                self.minimum_list.push_back(self.minimum_list.back())
        super().__init__(*args)

    def push(self, x: int) -> None:
        """
        Добавляет элемент в конец стека
        :param x: значение добавленного элемента
        :return: Ничего не возвращает
        """
        if self.minimum_list.is_empty() or self.minimum_list.back() > x:
            self.minimum_list.push_back(x)
        else:
            self.minimum_list.push_back(self.minimum_list.back())
        super().push_back(x)

    def pop(self) -> None:
        """
        Удаление элемента из конца стека
        :return: Ничего не возвращает
        """
        self.minimum_list.pop_back()
        return super().pop_back()

    def top(self) -> int:
        """
        Взятие элемента с конца стека.
        :return: Возвращает искомый элемент
        """
        return super().back()

    def min(self) -> int:
        """
        Взятие элемента с наименьшим значением.
        :return: Возвращает искомый элемент
        """
        return self.minimum_list.back()
