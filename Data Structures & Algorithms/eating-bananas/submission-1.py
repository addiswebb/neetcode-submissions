class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        o = max(piles)
        l,r=1,o
        while l<=r:
            n = (l+r)//2
            t = 0
            for p in piles:
                t  += math.ceil(p/n)
            if t <= h:
                o = min(n,o)
                r = n-1
            else:
                l = n+1
        return o