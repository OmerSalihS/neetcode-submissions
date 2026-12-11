class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dmap=[]
        for i in nums:
            if i in dmap:
                return True
            dmap.append(i)
        return False