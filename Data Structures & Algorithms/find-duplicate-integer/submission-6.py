class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        l,r=0,0
        while l==0 or nums[l]!=nums[r]:
            l = nums[l]
            r = nums[nums[r]]
        r=0 
        while nums[l]!=nums[r]:
            l = nums[l]
            r = nums[r]
        
        return nums[r]
            