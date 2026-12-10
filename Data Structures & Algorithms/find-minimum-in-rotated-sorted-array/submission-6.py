class Solution:
    def findMin(self, nums: List[int]) -> int:
        low = 0
        high = len(nums) - 1
        minVal = float("inf")

        while low < high:
            mid = int(low + (high - low) / 2)
            minVal = min(minVal, nums[mid])

            if nums[mid] > nums[high]:
                low = mid + 1
            else:
                high = mid - 1
        
        return min(minVal, nums[low])