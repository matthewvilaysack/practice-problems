# 47. Permutations II

# Approach: generate all permutations with backtracking (duplicates included),
# skip any copy already in result.
# Time:  O(n * n! * P) — explores all n! orderings, and each leaf does a linear
#        `not in` scan over up to P stored lists, O(n) per comparison.
#        Worst case (all distinct, P = n!): O(n * (n!)^2).
# Space: O(n * P) for result (P <= n!), plus O(n) for the recursion stack,
#        combo, and used.

# The rule for the pruned versions (1 and 2): never try the same value twice in the same slot.
# In an interview, the seen set version is the easiest to explain.
# The sort + `not used[i-1]` version is the classic textbook answer: worth recognizing,
# but you don't have to write it that way.
import itertools
from collections import Counter
from typing import List


# 0. Backtrack over everything, skip copies already in result (the approach above)
class SolutionNotInResult:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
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


# 1. A seen set for each slot (easiest to understand)
# No sorting and no comparing with nums[i-1].
# Each call makes its own seen set, so it only applies to the slot that call is filling.
class SolutionSeenSet:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        result, combo = [], []
        used = [False] * len(nums)

        def backtrack():
            if len(combo) == len(nums):
                result.append(combo[:])
                return
            seen = set()                      # values already tried in THIS slot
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


# 2. A counter
# Loop over the distinct values instead of the indexes.
# Duplicates can't appear because each value only shows up once in the loop.
class SolutionCounter:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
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


# 3. Generate everything, then dedupe (simplest, but wasteful)
# Correct, but it still builds all n! permutations, including the repeats.
# Interviewers usually want you to prune.
class SolutionDedupe:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        return [list(p) for p in set(itertools.permutations(nums))]


# 4. Seen set per level, with full complexity notes
# Approach: backtracking over indices; a per-level `seen` set skips picking the
# same value twice at the same position, so duplicate branches are never built.
# Time:  O(n * n!) worst case (all distinct) — up to n! leaves, each node loops
#        over n indices, and each copy into result costs O(n). Far less with duplicates.
# Space: O(n^2) extra — recursion depth n, with a `seen` set of up to n values at
#        each active level; plus O(n) for combo and used. Output is O(n * P), P <= n!.
class SolutionSeenSet2:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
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
