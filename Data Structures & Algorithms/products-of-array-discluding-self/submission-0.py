class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        x = 1
        res = [1] * len(nums)
        for i,n in enumerate(nums):
            res[i]*=x
            x*=n

        x=1
        for i,n in reversed(list(enumerate(nums))):
            res[i]*=x
            x*=n
        return res

