class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        i = 0
        j = 1
        temps = temperatures
        result = [0] * len(temps)
        stack = []

        for i in range(len(temps)):
            while stack and stack[-1][1] < temps[i]:
                j, _ = stack.pop()
                result[j] = i - j
            stack.append((i, temps[i]))
        
        return result