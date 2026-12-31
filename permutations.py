# 46. Permutations
# All three return the n! permutations. Counting the output, space is O(n * n!) for each.
# For interviews, #2 is the easiest to explain, and #1 is the most efficient.
from typing import List


# 1. Swap in place
# Time O(n * n!). Auxiliary space O(n).
class SolutionSwap:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        n = len(nums)

        def backtrack(idx):
            if idx == n:
                result.append(nums[:])                      # save a copy
                return
            for start in range(idx, n):
                nums[idx], nums[start] = nums[start], nums[idx]   # choose: move nums[start] into slot idx
                backtrack(idx + 1)                                # fill the next slot
                nums[idx], nums[start] = nums[start], nums[idx]   # undo

        backtrack(0)
        return result


# 2. Append/pop with an `in combo` check
# Time O(n^2 * n!), because each `in` check costs O(n). Auxiliary space O(n).
# Only works when the numbers are distinct.
class SolutionAppendPop:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result, combo = [], []

        def backtrack():
            if len(combo) == len(nums):
                result.append(combo[:])   # save a copy
                return
            for x in nums:
                if x in combo:            # already placed, skip
                    continue
                combo.append(x)           # choose
                backtrack()               # explore
                combo.pop()               # undo

        backtrack()
        return result


# 3. Pass along what's left
# Time O(n * n!). Auxiliary space O(n^2), because each recursion level holds its own copies.
class SolutionRemaining:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []

        def backtrack(remaining, combo):
            if not remaining:
                result.append(combo)      # combo is already a new list
                return
            for i in range(len(remaining)):
                backtrack(remaining[:i] + remaining[i+1:],   # everything except remaining[i]
                          combo + [remaining[i]])            # add remaining[i]

        backtrack(nums, [])
        return result
