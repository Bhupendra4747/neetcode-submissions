class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        maxl = 0
        s = set(nums)
        # nlist = [s]
        for num in s:
            # check if num is starting point
            if (num-1) not in s:
                temp = 1
                while((num+1) in s):
                    temp += 1
                    num += 1
                maxl = max(maxl, temp)
        return maxl



        