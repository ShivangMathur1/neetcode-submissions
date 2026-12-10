class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        ans = []
        curr = []
        letterMap = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}

        def dfs(i):
            if i >= len(digits):
                if curr:
                    ans.append("".join(curr))
                return
            for j in letterMap[digits[i]]:
                curr.append(j)
                dfs(i + 1)
                curr.pop()
        
        dfs(0)
        return ans