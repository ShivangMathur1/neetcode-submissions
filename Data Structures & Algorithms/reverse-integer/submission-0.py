class Solution:
    def reverse(self, x: int) -> int:
        sign = 1 if x >= 0 else -1

        x *= sign

        r = 0
        while x:
            r *= 10
            r += x % 10
            x //= 10
        
        r *= sign
        if not -(1 << 31) < r < (1 << 31) - 1:
            return 0
        return r