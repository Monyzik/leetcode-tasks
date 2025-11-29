# 75. Sort Colors
from functools import cmp_to_key
from typing import Callable, Any, TypeVar

T = TypeVar("T")


class Solution:
    @staticmethod
    def bubble_sort(a: list[T],
                    key: Callable[[T], Any] | None = None,
                    cmp: Callable[[T, T], int] | None = None) -> None:
        """
        Сортировка пузырьком (О(n ^ 2))
        :param a: Массив объектов, который необходимо отсортировать.
        :param key: Ключ по которому будет производиться сортировка (по умолчанию сортирует по возрастанию)
        :param cmp: оператор сравнения (переводится в key)
        :return: Возвращает отсортированный по ключу массив
        """
        if key is not None and cmp is not None:
            raise ValueError("Невозможно отсортировать по cmp и key одновременно")
        if cmp is not None:
            key = cmp_to_key(cmp)
        if key is None:
            key = lambda x: x
        length = len(a)
        for i in range(length - 1):
            for j in range(length - i - 1):
                if key(a[j]) > key(a[j + 1]):
                    a[j], a[j + 1] = a[j + 1], a[j]

    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        self.bubble_sort(nums)
