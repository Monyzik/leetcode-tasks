# Counting Sort 2

import os


def countingSort(a):
    minimum, maximum = min(a), max(a)
    d = maximum - minimum + 1
    counter = [0] * d
    result = []
    for x in a:
        counter[x - minimum] += 1
    for i in range(0, d):
        for j in range(counter[i]):
            result.append(i + minimum)
    return result


if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    arr = list(map(int, input().rstrip().split()))

    result = countingSort(arr)

    fptr.write(' '.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
