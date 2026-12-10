class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        ans = []
        curr = []
        s = [0]
        candidates.sort()

        def dfs(i):
            if s[0] == target:
                ans.append(curr[:])
                return
            if i >= len(candidates) or s[0] > target:
                return
            
            curr.append(candidates[i])
            s[0] += candidates[i]
            dfs(i + 1)

            curr.pop()
            s[0] -= candidates[i]
            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i += 1
            dfs(i + 1)
        
        dfs(0)

        return ans