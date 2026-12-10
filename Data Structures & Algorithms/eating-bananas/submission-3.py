class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left_k = 1
        right_k = max(piles)
        ans = right_k

        while left_k <= right_k:
            mid_k = left_k + (right_k - left_k) // 2

            h_cur = sum([math.ceil(i/mid_k) for i in piles])

            if h_cur > h:
                left_k = mid_k + 1
            else:
                ans = mid_k
                right_k = mid_k - 1
        
        return ans

