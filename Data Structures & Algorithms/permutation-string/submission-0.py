class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        m = len(s1)
        if m > len(s2):
            return False

        need = [0] * 26
        window = [0] * 26
        for i in range(m):                           # first window
            need[ord(s1[i]) - ord('a')] += 1
            window[ord(s2[i]) - ord('a')] += 1

        if window == need:
            return True

        for right in range(m, len(s2)):
            window[ord(s2[right]) - ord('a')] += 1       # char coming in
            window[ord(s2[right - m]) - ord('a')] -= 1   # char leaving
            if window == need:
                return True
        return False