class Solution:
    def countSubstrings(self, s: str) -> int:
        ct=0
        def expand(left:int, right:int):
            nonlocal ct
            while left>=0 and right<len(s) and s[left]==s[right]:
                ct+=1
                left-=1
                right+=1
           
      
        for i in range(len(s)):
            expand(i,i)
            expand(i,i+1)
        return ct
