class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        maxLen = 0
        for i in nums:
            if i - 1 not in nums:
                start = i
                while i + 1 in nums:
                    i += 1
                maxLen = max(maxLen, i - start + 1)
        
        return maxLen