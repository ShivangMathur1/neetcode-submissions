class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low = 1
        high = max(piles)
        minRate = high

        while low <= high:
            mid = int(low + (high - low) / 2)

            time = sum([math.ceil(t / mid) for t in piles])
            print(mid, time)

            if time <= h:
                minRate = mid
                high = mid - 1
            else:
                low = mid + 1
            
        return minRate