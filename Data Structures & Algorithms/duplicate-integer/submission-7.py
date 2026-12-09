class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        Dmap=[]
        for i in nums:
            if i in Dmap:
                return True
            Dmap.append(i)
        return False