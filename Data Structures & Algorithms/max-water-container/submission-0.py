class Solution:
    def maxArea(self, height: list[int]) -> int:
        l, r= 0,len(height)-1
        best_v = 0
        while l < r:
            v = (r-l)*min(height[l],height[r])
            best_v=max(v,best_v)
            if height[l]<height[r]:
                l+=1
            else:
                r-=1

        return best_v
