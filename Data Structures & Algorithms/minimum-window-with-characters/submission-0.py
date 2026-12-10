class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need=[0]*26
        window=[0]*26
        if not t or len(t)>len(s):
            return ""
        need=Counter(t)
        window={}
        have, required =0,len(need)
        best_len=float("inf")
        best_left=0
        left=0
        
        for right in range(len(s)):
            c=s[right]
            window[c]=window.get(c,0)+1
            if c in need and window[c]==need[c]:
                have+=1
            while have==required:
                if(right-left+1)<best_len:
                    best_len=right-left+1
                    best_left=left
                out=s[left]
                window[out]-=1
                if out in need and window[out]<need[out]:
                    have-=1
                left+=1
        return "" if best_len==float("inf") else s[best_left:best_left+best_len]