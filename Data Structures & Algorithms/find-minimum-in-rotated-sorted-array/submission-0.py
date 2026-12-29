class Solution:
    def findMin(self, nums: List[int]) -> int:

        start,end = 0,len(nums)-1
        ans  =  float('inf')
        while(start <= end):
            mid = start + (end-start)//2
            curr = nums[mid]
        
            if(nums[start] > curr):
                ans = min(ans, curr)
                end = mid -1
            else :
                ans = min(ans,nums[start])
                start = mid + 1

        return ans

      