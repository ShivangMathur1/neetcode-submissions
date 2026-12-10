class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        curr = 0
        index = -1

        if sum([gas[i] - cost[i] for i in range(len(gas))]) < 0:
            return -1

        for i, (g, c) in enumerate(zip(gas, cost)):
            if curr + g >= c:
                curr += g - c
                if index == -1:
                    index = i
            else:
                curr = 0
                index = -1
        
        return index