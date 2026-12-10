class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for i in range(len(board))]
        columns = [set() for i in range(len(board[0]))]
        squares = [set() for i in range(len(board[0]))]
        for i in range(len(board)):
            print(*board[i])
            for j in range(len(board[0])):
                if board[i][j] == ".":
                    continue
                if board[i][j] not in rows[i]:
                    rows[i].add(board[i][j])
                else:
                    return False
                if board[i][j] not in columns[j]:
                    columns[j].add(board[i][j])
                else:
                    return False
                sqs = (i // 3) * 3 + (j // 3)
                if board[i][j] not in squares[sqs]:
                    squares[sqs].add(board[i][j])
                else:
                    return False
        
        return True