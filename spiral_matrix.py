# 54. Spiral Matrix
# Time O(m * n), where m is the number of rows and n is the number of cols. Extra space O(1) besides the output.


class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        max_row = len(matrix)
        max_col = len(matrix[0])
        min_col, min_row = 0, 0
        result = []
        while min_col < max_col and min_row < max_row:
            # Fill in the first row
            for c in range(min_col, max_col):
                result.append(matrix[min_row][c])
            min_row += 1

            # Rightmost col appending downward
            for r in range(min_row, max_row):
                result.append(matrix[r][max_col - 1])
            max_col -= 1

            # Bottom row fill out
            if min_row < max_row:
                # Fill the bottom row from right to left
                for b in range(max_col - 1, min_col - 1, -1):
                    result.append(matrix[max_row - 1][b])
                # Spiral moves minus one
                max_row -= 1

            # Leftmost column fill out
            if min_col < max_col:
                # Fill the leftmost column from bottom to top
                for l in range(max_row - 1, min_row - 1, -1):
                    result.append(matrix[l][min_col])
                # Spiral moves plus one
                min_col += 1
        return result


print(Solution().spiralOrder([[1, 2, 3],
                              [4, 5, 6],
                              [7, 8, 9]]))   # [1, 2, 3, 6, 9, 8, 7, 4, 5]
