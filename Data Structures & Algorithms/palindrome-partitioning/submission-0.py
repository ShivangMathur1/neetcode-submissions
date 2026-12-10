class Solution:
    def partition(self, s: str) -> List[List[str]]:
        ans = []
        curr = []

        def dfs(i):
            if i >= len(s):
                ans.append(curr[:])
                return
            
            for j in range(i, len(s)):
                if isPalindrome(s, i, j):
                    curr.append(s[i:j + 1])
                    dfs(j + 1)
                    curr.pop()
        
        def isPalindrome(s, i, j):
            while i < j:
                if s[i] != s[j]:
                    return False
                i += 1
                j -= 1
            
            return True
        
        dfs(0)

        return ans