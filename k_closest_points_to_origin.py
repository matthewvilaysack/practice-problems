import heapq


class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        cnds = []

        for x, y in points:
            d = -float(x * x + y * y)
            heapq.heappush(cnds, (d, [x, y]))
            if len(cnds) == k + 1:
                heapq.heappop(cnds)

        result = [x[1] for x in cnds]
        return result
