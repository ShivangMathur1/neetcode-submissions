class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        ans = 0
        for i in range(len(nums)):
            if (nums[i] - 1) in num_set:
                continue
            seq_len = 1
            j = nums[i]
            while (j + 1) in num_set:
                seq_len += 1
                j += 1
            ans = max(ans, seq_len)
        return ans