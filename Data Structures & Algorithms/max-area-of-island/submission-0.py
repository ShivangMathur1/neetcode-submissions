class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        area = 0
        visited = set()

        def dfs(r, c):
            if r < 0 or r >= len(grid) or \
            c < 0 or c >= len(grid[0]) or \
            grid[r][c] != 1 or (r, c) in visited:
                return 0
            
            visited.add((r, c))

            return 1 + dfs(r + 1, c) + dfs(r, c + 1) + dfs(r - 1, c) + dfs(r, c - 1)

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1 and (i, j) not in visited:
                    area = max(area, dfs(i, j))
        
        return area