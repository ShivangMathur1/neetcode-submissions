class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [0] * 9
        columns = [0] * 9
        squares = [0] * 9

        for i in range(9):
            print(*board[i])
            for j in range(9):
                if board[i][j] == ".":
                    continue
                bit = (1 << (int(board[i][j]) - 1))
                if bit & rows[i]:
                    return False
                if bit & columns[j]:
                    return False
                sqs = (i // 3) * 3 + (j // 3)
                if bit & squares[sqs]:
                    return False

                rows[i] |= bit
                columns[j] |= bit
                squares[sqs] |= bit
        
        return True