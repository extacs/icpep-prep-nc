class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # trying pointers 

        n = len(nums)
        product = [1] * n
        
        left_prod = 1
        for i in range(n):
            product[i] = left_prod
            left_prod *= nums[i]

        right_prod = 1
        for i in range(n-1, -1, -1):
            product[i] *= right_prod
            right_prod *= nums[i]


        
                

            
        
        return product