class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet=set(nums)
        max_length=0
        for ele in numSet:
            length=0
            if ele-1 not in numSet:
                while(ele+length in numSet):
                    length+=1
                max_length=max(max_length,length)

        return max_length
                
            
        # nums=sorted(set(nums))
        # if not nums:
        #     return 0
        # print(nums)
        # count=1
        # max_count=1
        # for i in range(len(nums)-1):
        #     if(nums[i+1]-nums[i]==1):
        #         count+=1
        #         max_count=max(count,max_count)
        #     else:
                
        #         count=1
        # return max_count
