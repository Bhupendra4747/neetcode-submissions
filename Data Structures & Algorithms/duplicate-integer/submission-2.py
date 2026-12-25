class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        numCount = {}
        for i in nums:
            if numCount.get(i,0) == 0:
                numCount[i] = 1
            else : 
                return True
        
        return False
        