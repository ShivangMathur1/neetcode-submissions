class Solution:

    def encode(self, strs: List[str]) -> str:
        ans = ""
        for s in strs:
            ans += str(len(s)) + "@" + s
        
        return ans

    def decode(self, s: str) -> List[str]:
        i = 0
        ans = []
        while i < len(s):
            l = ""
            while s[i] != "@":
                l += s[i]
                i += 1
            length = int(l)
            i += 1

            ans.append(s[i:i + length])
            i += length
        
        return ans



