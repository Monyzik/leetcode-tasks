# Counting Sort 3

import os


def counting_sort(a: list[int]) -> list[int]:
    minimum, maximum = min(a), max(a)
    counter = [0] * 100
    for x in a:
        counter[x] += 1
    return counter


if __name__ == '__main__':
    n = int(input())
    arr = []
    for i in range(n):
        a, b = input().split()
        arr.append(int(a))
    arr = counting_sort(arr)
    p = [0] * 100
    p[0] = arr[0]
    for i in range(99):
        p[i + 1] = arr[i + 1] + p[i]
    print(*p)
