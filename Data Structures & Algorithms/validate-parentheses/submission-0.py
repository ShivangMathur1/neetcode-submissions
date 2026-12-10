class Solution:
    def isValid(self, s: str) -> bool:
        Map = {")": "(", "]": "[", "}": "{"}
        stack = []

        for i in s:
            if i not in Map:
                stack.append(i)
            elif stack and stack[-1] == Map[i]:
                stack.pop()
            else:
                return False
        
        return not stack
