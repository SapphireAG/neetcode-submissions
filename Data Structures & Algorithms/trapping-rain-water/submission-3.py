
class Solution:
    def trap(self, height: List[int]) -> int:
        
        # trapped=0
        # for i, h in enumerate(height):
        #     if(i==0 or i==len(height)-1):
        #         continue
        #     maxL=max(height[0:i])
        #     maxR=max(height[i+1:len(height)])
        #     trapped+=max(0,min(maxL,maxR)-h)
        # return trapped
        if not height:
            return 0
        left, right = 0, len(height) - 1
        maxL, maxR = height[left], height[right]
        res = 0
        while left < right:
            if maxL < maxR:
                left += 1
                maxL = max(maxL, height[left])
                res += maxL - height[left]
            else:
                right -= 1
                maxR = max(maxR, height[right])
                res += maxR - height[right]
        return res

            

            