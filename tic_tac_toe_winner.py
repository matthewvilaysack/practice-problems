# Tic Tac Toe winner from a 1D board
# Given a square board as a flat list (row by row, "X", "O", or "." for empty),
# return "X" or "O" for a full row, column, or diagonal, "in progress" if there's
# no winner and empty cells remain, or "draw" if the board is full.
# Time O(n^2) for both versions. Space O(n^2) for the grid version, O(n) for the flat one.


# 1. Build a 2D grid first
def get_winner_grid(board):
    n = int(len(board) ** 0.5)   # 9 cells -> 3x3, 16 cells -> 4x4

    # Turn the flat list into a 2D grid so we can use grid[row][col]
    grid = [board[i * n:(i + 1) * n] for i in range(n)]

    for player in ["X", "O"]:

        # Check rows
        for r in range(n):
            if grid[r] == [player] * n:
                return player

        # Check columns
        for c in range(n):
            column = [grid[r][c] for r in range(n)]
            if column == [player] * n:
                return player

        # Check diagonals
        diagonal = [grid[i][i] for i in range(n)]
        anti_diagonal = [grid[i][n - 1 - i] for i in range(n)]
        if diagonal == [player] * n or anti_diagonal == [player] * n:
            return player

    # No winner
    if "." in board:
        return "in progress"
    return "draw"


# 2. Index the flat list directly: cell (r, c) is board[r * n + c]
def get_winner_flat(board):
    n = int(len(board) ** 0.5)   # 9 cells -> 3x3, 16 cells -> 4x4

    for player in ["X", "O"]:
        win = [player] * n       # e.g. ["X", "X", "X"]

        # Check rows
        for r in range(n):
            row = [board[r * n + c] for c in range(n)]
            if row == win:
                return player

        # Check columns
        for c in range(n):
            col = [board[r * n + c] for r in range(n)]
            if col == win:
                return player

        # Check diagonals
        diagonal = [board[i * n + i] for i in range(n)]
        anti_diagonal = [board[i * n + (n - 1 - i)] for i in range(n)]
        if diagonal == win or anti_diagonal == win:
            return player

    # No winner
    if "." in board:
        return "in progress"
    return "draw"


print(get_winner_flat(["X", "X", "X",
                       "O", "O", ".",
                       ".", ".", "."]))   # X
