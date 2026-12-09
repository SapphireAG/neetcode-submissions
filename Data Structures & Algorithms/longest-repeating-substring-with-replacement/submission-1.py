class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        count={}
        left=0
        res=0
        for right in range(len(s)):
            count[s[right]]=count.get(s[right],0)+1

            while(right-left+1)-max(count.values())>k:
                count[s[left]]-=1
                left+=1
            res=max(right-left+1,res)
        return res
        # left=0
        # right=0
        # l=1
        # max_len=0
        # c=[c for c in s]
        # while right<len(s):
        #     # perm_c=s[left]
            
        #     if(s[right]==s[left]): #extending the permanent char
        #         l+=1
        #     if(c[right]!=c[left] and k!=0): #number of replacements is non zero yet 
        #        # c[right]=c[left]
        #         k-=1
        #         l+=1
        #     max_len=max(max_len,l)
        #     #length of substring
        #     if(s[right]!=s[left] and k==0):#replacements are over so this char is the start of a new string 
        #         l=1
        #         left+=1
        #     right+=1
        # return max_len

