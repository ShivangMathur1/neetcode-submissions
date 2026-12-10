class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        chars = set()
        i, j = 0, 0
        maxLength = 0

        while j < len(s):
            while j < len(s) and s[j] not in chars:
                chars.add(s[j])
                j += 1
            maxLength = max(maxLength, len(chars))

            while i < j < len(s) and s[j] in chars:
                chars.remove(s[i])
                i += 1
        
        return maxLength
