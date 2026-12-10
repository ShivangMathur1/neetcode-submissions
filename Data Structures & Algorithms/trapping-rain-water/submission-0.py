class Solution:
    def trap(self, height: List[int]) -> int:
        water = [0] * len(height)

        curr = 0
        for i in range(len(height)):
            curr = max(curr, height[i])
            water[i] = curr
        
        curr = 0
        for i in range(len(height) - 1, -1, -1):
            curr = max(curr, height[i])
            water[i] = min(water[i], curr) - height[i]
        
        return sum(water)