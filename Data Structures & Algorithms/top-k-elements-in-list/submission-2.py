class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        keys=list(set(nums))
        count_d=dict.fromkeys(keys,0)
        res=[]
        for n in nums:
            count_d[n]+=1
        sorted_by_val=dict(sorted(count_d.items(),key=lambda item: item[1],reverse=True))
        return list(sorted_by_val.keys())[:k]