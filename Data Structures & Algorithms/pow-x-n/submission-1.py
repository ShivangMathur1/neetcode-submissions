class Solution:
    def myPow(self, x: float, n: int) -> float:
        ans = 1

        if n >= 1:
            for i in range(n):
                ans *= x
        elif n < 1:
            for i in range(-n):
                ans /= x
        return ans