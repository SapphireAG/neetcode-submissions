class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        chars_s=[*s]
        chars_t=[*t]
        chars_s.sort()
        chars_t.sort()
        if (len(s)!=len(t)): return False 
        
        return all(chars_s[i]==chars_t[i] for i in range(len(s)))

        