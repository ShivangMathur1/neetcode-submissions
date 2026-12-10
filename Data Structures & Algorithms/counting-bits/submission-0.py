class Solution:
    def countBits(self, n: int) -> List[int]:
        ans = []

        for num in range(n + 1):
            curr = 0
            while num:
                if num % 2:
                    curr += 1
                num = num >> 1
            ans.append(curr)
        
        return ans