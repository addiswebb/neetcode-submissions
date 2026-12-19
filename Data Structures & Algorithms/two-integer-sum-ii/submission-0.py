class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l =0
        r =0
        while True:
            n = numbers[l]+numbers[len(numbers)-r-1]
            if n > target:
                r+=1
            elif n < target:
                l+=1
            else:
                return [l+1, len(numbers)-r]