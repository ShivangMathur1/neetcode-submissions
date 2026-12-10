class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = {}
        i = 0
        maxFreq = 0

        for j in range(len(s)):
            freq[s[j]] = 1 + freq.get(s[j], 0)
            maxFreq = max(maxFreq, freq[s[j]])

            if (j - i + 1) - maxFreq > k:
                freq[s[i]] -= 1
                i += 1
        
        return j - i + 1