class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        min_k, max_k = 1, max(piles)


        while min_k <= max_k:
            mid_k = min_k + (max_k - min_k) // 2
            mid_hours = sum([math.ceil(float(pile) / mid_k) for pile in piles])

            if mid_hours > h:
                min_k = mid_k + 1
            else:
                ans = mid_k
                max_k = mid_k - 1

        
        return ans