class Solution:
    def trap(self, height: List[int]) -> int:
        

        l, r = 0, len(height) - 1
        water = 0
        leftLevel = height[l]
        rightLevel = height[r]

        while l < r:
            if leftLevel < rightLevel:
                l += 1
                leftLevel = max(leftLevel, height[l])
                water += leftLevel - height[l]
            else:
                r -= 1
                rightLevel = max(rightLevel, height[r])
                water += rightLevel - height[r]
                
        return water