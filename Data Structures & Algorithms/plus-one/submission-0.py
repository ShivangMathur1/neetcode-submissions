class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        curr = 1

        i = len(digits) - 1

        while curr and i >= 0:
            curr += digits[i]
            digits[i] = curr % 10
            curr //= 10
            i -= 1
        
        if curr:
            digits.insert(0, curr)
        

        return digits