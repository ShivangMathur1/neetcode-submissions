class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        if 0 not in nums:
            return 0

        n = len(nums) + 1

        return n * (n - 1) // 2 - sum(nums)