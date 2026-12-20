class Solution:
    def findMin(self, nums: List[int]) -> int:
        prev = 5001
        m = 5001
        for i, n in enumerate(nums):
            if n < prev and i > 0:
                return n
            prev = n
            m = min(n,m)
        return m