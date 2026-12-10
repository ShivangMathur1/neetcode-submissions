class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        ans = []
        curr = []
        cols = set()
        diags = set()
        altdiags = set()


        def dfs(i):
            if i >= n:
                ans.append(["." * j + "Q" + "." * (n - 1 - j)  for _, j in curr])
                return

            for j in range(n):
                if not (j in cols or i - j in diags or i + j in altdiags):
                    curr.append((i, j))
                    cols.add(j)
                    diags.add(i - j)
                    altdiags.add(i + j)

                    dfs(i + 1)
                    
                    curr.pop()
                    cols.remove(j)
                    diags.remove(i - j)
                    altdiags.remove(i + j)
            
        dfs(0)
        return ans
            