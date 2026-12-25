class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        right_prod = []
        tem_prod = 1
        for num in nums:
            tem_prod *= num
            right_prod.append(tem_prod)
        rev_prod = []
        tem_prod = 1
        for num in reversed(nums):
            tem_prod *= num
            rev_prod.append(tem_prod)
        rev_prod.reverse()
        prod_exp_self = [] 
        prod_exp_self.append(rev_prod[1])
        
        for i in range(1, len(nums) -1):
            prod_exp_self.append(right_prod[i-1] * rev_prod[i+1])
        prod_exp_self.append(right_prod[len(nums)-2])
        return prod_exp_self
