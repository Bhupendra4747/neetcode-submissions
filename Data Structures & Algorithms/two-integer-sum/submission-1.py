class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)
        indices = {} # val -> ind
        for i in range(n):
            diff = target - nums[i]
            if diff in indices:
                return [indices[diff], i]
            indices[nums[i]] = i
            

