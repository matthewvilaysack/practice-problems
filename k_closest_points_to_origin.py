# Matthew Vilaysack solution 12/03/2026
# random practice setup lol 
import heapq
from typing import List


class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # Maintaining a heap with k elements -> O(k) space
        # Iterating over N points -> O(N) space
        cnds = [] # [(distance, coordinate)]

        # maintain a min heap using negative values for the distance 
        for x, y in points:
            # (sqrt((x1 - x2)^2 + (y1 - y2)^2))
            d = -float(x * x + y * y)
            heapq.heappush(cnds, (d, [x, y]))
            if len(cnds) == k + 1:
                heapq.heappop(cnds)

        result = [x[1] for x in cnds]
        return result

