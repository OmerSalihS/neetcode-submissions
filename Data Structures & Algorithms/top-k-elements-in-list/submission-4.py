class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count ={}
        freq=[]
        for i in range(len(nums)+1):
            freq.append([])
        
        for i in nums:
            count[i]=1+count.get(i,0)
        
        for i, n in count.items():
            freq[n].append(i)
        res=[]
        for i in range(len(freq)-1,0,-1):
            for c in freq[i]:
                res.append(c)
            if len(res)==k:
                return res

        
        