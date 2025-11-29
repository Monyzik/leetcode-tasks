# 347. Top K Frequent Elements

from typing import List


def counting(a: list[int]) -> list[int]:
    minimum, maximum = min(a), max(a)
    d = maximum - minimum + 1
    counter = [0] * d
    result = []
    for x in a:
        counter[x - minimum] += 1
    return counter


class Solution:

    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mn = min(nums)
        cnt = counting(nums)
        a = []
        for i in range(len(cnt)):
            a.append((cnt[i], i + mn))
        a = sorted(a, key=lambda x: x[0], reverse=True)
        ans = []
        for i in range(k):
            ans.append(a[i][1])
        return ans


print(Solution().topKFrequent([4, 1, -1, 2, -1, 2, 3], 2))
