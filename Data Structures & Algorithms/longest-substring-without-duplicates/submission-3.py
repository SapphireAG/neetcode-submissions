class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen=set()
        left=0
        right=0
        max_len=0
        while(right<len(s)):
            if(s[right] in seen):
                seen.remove(s[left])
                left+=1
            else:
                seen.add(s[right])
                right+=1
                max_len=max(max_len,right-left)
        return max_len
            
            

            