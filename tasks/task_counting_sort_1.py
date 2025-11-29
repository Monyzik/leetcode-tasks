# Counting Sort 1

import os


def countingSort(a):
    minimum, maximum = min(a), max(a)
    d = maximum - minimum + 1
    counter = [0] * 100
    for x in a:
        counter[x] += 1
    return counter


if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    arr = list(map(int, input().rstrip().split()))

    result = countingSort(arr)

    fptr.write(' '.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
