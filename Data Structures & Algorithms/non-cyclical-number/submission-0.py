class Solution:
    def isHappy(self, n: int) -> bool:
        def sumDigits(n):
            m = 0
            while n:
                x = n % 10
                n  = n // 10
                m += x * x
            
            return m
        slow = n
        fast = sumDigits(n)

        while slow != fast:
            fast = sumDigits(fast)
            fast = sumDigits(fast)
            slow = sumDigits(slow)
        
        return True if fast == 1 else False

        