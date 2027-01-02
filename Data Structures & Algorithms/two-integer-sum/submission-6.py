class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        m = dict()
        for i,n in enumerate(nums):
            x = target-n
            if x in m:
                return [m[x],i]
            m[n]=i
        return []