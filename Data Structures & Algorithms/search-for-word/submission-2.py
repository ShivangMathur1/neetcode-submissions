class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        l = [0]
        visited = set()
        
        def dfs(i, j):
            if l[0] >= len(word):
                return True
            
            found = False
            if (i, j) not in visited and word[l[0]] == board[i][j]:
                l[0] += 1
                visited.add((i, j))
                if i > 0:
                    found = found or dfs(i - 1, j)
                if i < len(board) - 1:
                    found = found or dfs(i + 1, j)
                if j > 0:
                    found = found or dfs(i, j - 1)
                if j < len(board[0]) - 1:
                    found = found or dfs(i, j + 1)
                l[0] -= 1
                visited.remove((i, j))
            return found

        if len(board) == len(board[0]) == 1:
            return board[0][0] == word
        for i in range(len(board)):
            for j in range(len(board[i])):
                if dfs(i, j):
                    return True
        
        return False