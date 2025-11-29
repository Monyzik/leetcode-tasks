# 509. Fibonacci Number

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


class Solution:
    def fib(self, n: int) -> int:
        if n < 0:
            raise ValueError
        if n == 0:
            return 0
        return matrix_binary_pow([[1, 1], [1, 0]], n)[0][1]
