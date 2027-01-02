class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        x = 1
        n = len(nums)
        res = [1] * n
        for i in range(n):
            res[i]*=x
            x*=nums[i]

        x=1
        for i in range(n-1,-1,-1):
            res[i]*=x
            x*=nums[i]
        return res