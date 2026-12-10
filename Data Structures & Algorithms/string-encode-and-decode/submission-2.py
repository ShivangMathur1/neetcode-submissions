class Solution:

    def encode(self, strs: List[str]) -> str:
        code = ""
        for i in strs:
            code += str(len(i)) + "#" + i
        return code

    def decode(self, s: str) -> List[str]:
        i = 0
        print(s)
        strs = []
        while i < len(s):
            j = i
            while s[i] != "#":
                i += 1
            print(s[i])
            l = int(s[j:i])
            strs.append(s[i + 1: i + 1 + l])
            i = i + 1 + l
        
        return strs