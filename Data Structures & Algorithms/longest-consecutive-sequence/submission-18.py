class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numbers=set(nums)
        max_count=0
        for i in numbers:
            if (i-1) not in numbers:
                count=0
                while (i+count) in numbers: 
                    count+=1
                max_count=max(max_count,count)
            
        return max_count
        