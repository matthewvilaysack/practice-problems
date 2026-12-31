class SolutionSwap:
    def permute(self, nums: list[int]) -> list[list[int]]:
        result = []
        n = len(nums)

        def backtrack(idx):
            if idx == n:
                result.append(nums[:])
                return
            for start in range(idx, n):
                nums[idx], nums[start] = nums[start], nums[idx]
                backtrack(idx + 1)
                nums[idx], nums[start] = nums[start], nums[idx]

        backtrack(0)
        return result


class SolutionAppendPop:
    def permute(self, nums: list[int]) -> list[list[int]]:
        result, combo = [], []

        def backtrack():
            if len(combo) == len(nums):
                result.append(combo[:])
                return
            for x in nums:
                if x in combo:
                    continue
                combo.append(x)
                backtrack()
                combo.pop()

        backtrack()
        return result


class SolutionRemaining:
    def permute(self, nums: list[int]) -> list[list[int]]:
        result = []

        def backtrack(remaining, combo):
            if not remaining:
                result.append(combo)
                return
            for i in range(len(remaining)):
                backtrack(remaining[:i] + remaining[i + 1 :], combo + [remaining[i]])

        backtrack(nums, [])
        return result
