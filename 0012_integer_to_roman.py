# 12. Integer to Roman
# Greedy: take the largest value that fits. The subtractive pairs (CM, IV, ...) are in the table.
# Time O(1). Space O(1), the table has 13 entries.


class Solution:
    def intToRoman(self, num: int) -> str:
        nums = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
        romans = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]
        res = ""
        for i in range(len(nums)):
            while num >= nums[i]:
                res += romans[i]
                num -= nums[i]
        return res


print(Solution().intToRoman(1994))   # MCMXCIV
print(Solution().intToRoman(3749))   # MMMDCCXLIX
print(Solution().intToRoman(58))     # LVIII
print(Solution().intToRoman(4))      # IV
