class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        minVal = prices[0]
        for i in range(1, len(prices)):
            if prices[i] > minVal:
                profit = max(profit, prices[i] - minVal)
            else:
                minVal = prices[i]
        
        return profit
            