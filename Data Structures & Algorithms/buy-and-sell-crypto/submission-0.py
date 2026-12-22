class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_p = 0
        lowest=prices[0]
        for p in prices[1:]:
            profit=p-lowest
            if p < lowest:
                lowest=p
            max_p=max(max_p,profit)
        return max_p