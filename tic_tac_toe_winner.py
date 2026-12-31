def get_winner_grid(board):
    n = int(len(board) ** 0.5)

    grid = [board[i * n : (i + 1) * n] for i in range(n)]

    for player in ["X", "O"]:
        for r in range(n):
            if grid[r] == [player] * n:
                return player

        for c in range(n):
            column = [grid[r][c] for r in range(n)]
            if column == [player] * n:
                return player

        diagonal = [grid[i][i] for i in range(n)]
        anti_diagonal = [grid[i][n - 1 - i] for i in range(n)]
        if diagonal == [player] * n or anti_diagonal == [player] * n:
            return player

    if "." in board:
        return "in progress"
    return "draw"


def get_winner_flat(board):
    n = int(len(board) ** 0.5)

    for player in ["X", "O"]:
        win = [player] * n

        for r in range(n):
            row = [board[r * n + c] for c in range(n)]
            if row == win:
                return player

        for c in range(n):
            col = [board[r * n + c] for r in range(n)]
            if col == win:
                return player

        diagonal = [board[i * n + i] for i in range(n)]
        anti_diagonal = [board[i * n + (n - 1 - i)] for i in range(n)]
        if diagonal == win or anti_diagonal == win:
            return player

    if "." in board:
        return "in progress"
    return "draw"


print(get_winner_flat(["X", "X", "X", "O", "O", ".", ".", ".", "."]))
