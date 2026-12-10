class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        queue = deque()
        visited = set()
        dist = 0

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 0:
                    queue.append((i, j))
                    visited.add((i, j))
        
        def check(r, c):
            if r < 0 or r >= len(grid) or \
            c < 0 or c >= len(grid[0]) or \
            grid[r][c] == -1 or (r, c) in visited:
                return

            visited.add((r, c))
            queue.append((r, c))

        while queue:
            for i in range(len(queue)):
                r, c = queue.popleft()
                grid[r][c] = dist
                check(r + 1, c)
                check(r - 1, c)
                check(r, c + 1)
                check(r, c - 1)
            dist += 1