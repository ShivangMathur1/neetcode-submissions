class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        queue = deque()
        time = 0
        fresh = [0]

        for i in range(len((grid))):
            for j in range( len(grid[0])):
                if grid[i][j] == 1:
                    fresh[0] += 1
                elif grid[i][j] == 2:
                    queue.append((i, j))
        
        
        def add(r, c):
            if r < 0 or r >= len(grid) or \
            c < 0 or c >= len(grid[0]) or \
            grid[r][c] != 1:
                return
            queue.append((r, c))
            grid[r][c] = 2
            fresh[0] -= 1

        while fresh[0] > 0 and queue:
            for i in range(len(queue)):
                r, c = queue.popleft()
                add(r + 1, c)
                add(r - 1, c)
                add(r, c + 1)
                add(r, c - 1)
            time += 1
                
        return time if not fresh[0] else -1