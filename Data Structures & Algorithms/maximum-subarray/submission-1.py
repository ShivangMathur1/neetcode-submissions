class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxVal = nums[-1]
        s = 0

        for i in range(len(nums)):
            if s < 0:
                s = 0
            s += nums[i]
            maxVal = max(s, maxVal)
        
        return maxVal

