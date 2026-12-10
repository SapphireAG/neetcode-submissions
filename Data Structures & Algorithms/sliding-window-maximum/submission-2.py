class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        output =[]
        l=r=0
        q=collections.deque()
        while(r<len(nums)):
            while q and nums[q[-1]]<nums[r]:
                q.pop()
            q.append(r)
            #remove left val from window
            if l>q[0]:
                q.popleft()

            if (r+1)>=k:
                output.append(nums[q[0]])
                l+=1
            r+=1
        return output

    #     left=0
    #     right=k-1
    #     res=[]
    #     for left in range(len(nums)-k+1):
    #         res.append(max(nums[left:left+k]))
    #     return res

    # #heap
    #     heap=[]
    #     res=[] 
    #     for i,n in range(enumerate(nums)):
    #         heapq.heappush(heap,(-n,i))
    #         while(heap[0][1]<=i-k):
    #             heapq.heappop(heap)
    #         if i>=k-1:
    #             res.append(-heap[0][0])
    #     return res
