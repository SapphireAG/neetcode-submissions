class Solution:
    def rob(self, nums: List[int]) -> int:
        n=len(nums)
        if n==1:
            return nums[0]
        def rob_line(lo,hi):
            prev1,prev2=0,0
            for i in range(lo,hi+1):
                prev2,prev1=prev1,max(prev1,prev2+nums[i])
            return prev1
        return max(rob_line(0,n-2), rob_line(1,n-1))
# dp[i] the max amount of money gained till ith house 
#if i=0 is conisdered i=n-1 should not be considered 
#dp[i]=max(dp[i-1],dp[i-2]+nums[i])
#if 