# 70. Climbing Stairs

def matrix_multiply(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    if not a or not b or len(a[0]) != len(b):
        raise ValueError
    ans = [[0 for _ in range(len(b[0]))] for __ in range(len(a))]
    for i in range(len(a)):
        for j in range(len(b[0])):
            for k in range(len(b)):
                ans[i][j] += a[i][k] * b[k][j]
    return ans


def matrix_binary_pow(a: list[list[int]], n: int) -> list[list[int]]:
    if n <= 0:
        raise ValueError
    if n == 1:
        return a
    if n % 2:
        return matrix_multiply(a, matrix_binary_pow(a, n - 1))
    x = matrix_binary_pow(a, n // 2)
    return matrix_multiply(x, x)


def fibo(n: int) -> int:
    """
    Вычисление числа Фибоначчи с помощью бинарного возведения в степень матрицы [[1, 1], [1, 0]]
    Временная сложность O(log(n))
    :param n: Номер числа Фибоначчи
    :return: Число Фибоначчи
    """
    if n < 0:
        raise ValueError
    if n == 0:
        return 0
    return matrix_binary_pow([[1, 1], [1, 0]], n)[0][1]


class Solution:
    def climbStairs(self, n: int) -> int:
        return fibo(n + 1)
