class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans = []
        curr = []
        s = [0]

        def dfs(i):
            if s[0] == target:
                ans.append(curr[:])
                return
            if s[0] > target or i >= len(nums):
                return
            
            curr.append(nums[i])
            s[0] += nums[i]
            dfs(i)

            curr.pop()
            s[0] -= nums[i]
            dfs(i + 1)
        
        dfs(0)
        return ans