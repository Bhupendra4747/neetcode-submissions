class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = (nums)
        maxlen = 0
        
        for i,num in enumerate(nums):
            temp =0
            if (num -1) not in numset: # num is the starting point
                while num in numset:
                    temp +=1
                    num +=1
                maxlen = max(maxlen, temp)
        return maxlen

