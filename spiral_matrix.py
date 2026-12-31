class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        max_row = len(matrix)
        max_col = len(matrix[0])
        min_col, min_row = 0, 0
        result = []
        while min_col < max_col and min_row < max_row:
            for c in range(min_col, max_col):
                result.append(matrix[min_row][c])
            min_row += 1

            for r in range(min_row, max_row):
                result.append(matrix[r][max_col - 1])
            max_col -= 1

            if min_row < max_row:
                for b in range(max_col - 1, min_col - 1, -1):
                    result.append(matrix[max_row - 1][b])
                max_row -= 1

            if min_col < max_col:
                for r in range(max_row - 1, min_row - 1, -1):
                    result.append(matrix[r][min_col])
                min_col += 1
        return result


print(Solution().spiralOrder([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
