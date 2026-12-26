class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        right_p = []
        temp_prod = 1
        for n in nums:
            temp_prod *= n
            right_p.append(temp_prod)

        rev_p = []
        temp_prod = 1
        for n in reversed(nums):
            temp_prod *= n
            rev_p.append(temp_prod)
        rev_p.reverse()

        prod_exp_self = []
        prod_exp_self.append(rev_p[1])

        for i in range(1,len(nums) -1):
            prod_exp_self.append(right_p[i-1] * rev_p[i+1])
        
        prod_exp_self.append(right_p[len(nums)-2])

        return prod_exp_self
        