class Solution:
    def isPalindrome(self, s: str) -> bool:
        i, j = 0, len(s) - 1
        s = s.lower()

        while i < j:
            if not (ord('a') <= ord(s[i]) <= ord('z') or ord('0') <= ord(s[i]) <= ord('9')):
                i += 1
            elif not (ord('a') <= ord(s[j]) <= ord('z') or ord('0') <= ord(s[j]) <= ord('9')):
                j -= 1
            elif s[i] == s[j]:
                i += 1
                j -= 1
            else:
                return False

        return True