class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ans = []
        curr = []

        def dfs(i):
            if i >= len(nums):
                ans.append(curr[:])
                return
            for j in nums:
                if j not in curr:
                    curr.append(j)
                    dfs(i + 1)
                    curr.pop()
        
        dfs(0)
        return ans