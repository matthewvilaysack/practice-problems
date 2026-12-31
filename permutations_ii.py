import itertools
from collections import Counter


class SolutionNotInResult:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        result, combo = [], []
        used = [False] * len(nums)

        def backtrack():
            if len(combo) == len(nums):
                if combo not in result:
                    result.append(combo[:])
                return
            for i in range(len(nums)):
                if used[i]:
                    continue
                used[i] = True
                combo.append(nums[i])
                backtrack()
                combo.pop()
                used[i] = False

        backtrack()
        return result


class SolutionSeenSet:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        result, combo = [], []
        used = [False] * len(nums)

        def backtrack():
            if len(combo) == len(nums):
                result.append(combo[:])
                return
            seen = set()
            for i in range(len(nums)):
                if used[i] or nums[i] in seen:
                    continue
                seen.add(nums[i])
                used[i] = True
                combo.append(nums[i])
                backtrack()
                combo.pop()
                used[i] = False

        backtrack()
        return result


class SolutionCounter:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        result, combo = [], []
        count = Counter(nums)

        def backtrack():
            if len(combo) == len(nums):
                result.append(combo[:])
                return
            for x in count:
                if count[x] == 0:
                    continue
                count[x] -= 1
                combo.append(x)
                backtrack()
                combo.pop()
                count[x] += 1

        backtrack()
        return result


class SolutionDedupe:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        return [list(p) for p in set(itertools.permutations(nums))]


class SolutionSeenSet2:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        result, combo = [], []
        used = [False] * len(nums)

        def backtrack():
            if len(combo) == len(nums):
                result.append(combo[:])
                return

            seen = set()
            for i in range(len(nums)):
                if used[i] or nums[i] in seen:
                    continue
                seen.add(nums[i])
                used[i] = True
                combo.append(nums[i])
                backtrack()
                combo.pop()
                used[i] = False

        backtrack()
        return result
