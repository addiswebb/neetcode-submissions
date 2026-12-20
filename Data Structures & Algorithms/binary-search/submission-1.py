class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l,r=0, len(nums)-1
        while r>=l:
            i = (l+r)//2
            if nums[i]==target:
                return i
            elif nums[i] < target:
                l = i+1
            else:
                r = i-1
        return -1