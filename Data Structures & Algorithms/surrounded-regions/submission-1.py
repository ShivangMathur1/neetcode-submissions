class Solution:
    def solve(self, board: List[List[str]]) -> None:
        visited = set()

        def mark(r, c):
            if r < 0 or r >= len(board) or \
            c < 0 or c >= len(board[0]) or \
            board[r][c] == "X" or (r, c) in visited:
                return
            visited.add((r, c))
            board[r][c] = "."

            mark(r + 1, c)
            mark(r - 1, c)
            mark(r, c + 1)
            mark(r, c - 1)

        for i in range(len(board)):
            for j in range(len(board[0])):
                if (i in [0, len(board) - 1] or j in [0, len(board[0]) - 1]) and board[i][j] == "O":
                    mark(i, j)
        
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == "O":
                    board[i][j] = "X"
                elif board[i][j] ==".":
                    board[i][j] = "O"