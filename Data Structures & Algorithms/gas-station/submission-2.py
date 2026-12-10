class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum([gas[i] - cost[i] for i in range(len(gas))]) < 0:
            return -1
        
        total = 0
        index = 0
        for i, (g, c) in enumerate(zip(gas, cost)):
            total += g - c

            if total < 0:
                total = 0
                index = i + 1
        
        return index