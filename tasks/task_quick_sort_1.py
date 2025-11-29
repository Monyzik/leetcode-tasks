# Quicksort 1

# !/bin/python3

import math
import os
import random
import re
import sys


#
# Complete the 'quickSort' function below.
#
# The function is expected to return an INTEGER_ARRAY.
# The function accepts INTEGER_ARRAY arr as parameter.
#

def quick_sort(a: list[int]) -> list[int]:
    """
    Быстрая сортировка (О(n * log(n)))
    :param a: Массив объектов, который необходимо отсортировать.
    :return: Возвращает отсортированный по ключу массив
    """

    if len(a) <= 1:
        return a
    value = a[random.randint(0, len(a) - 1)]
    less = [x for x in a if x < value]
    equal = [x for x in a if x == value]
    greater = [x for x in a if x > value]
    return quick_sort(less) + equal + quick_sort(greater)


if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    arr = list(map(int, input().rstrip().split()))

    result = quick_sort(arr)

    fptr.write(' '.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
