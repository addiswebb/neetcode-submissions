class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        w=len(matrix[0])
        h=len(matrix)

        l,r=0,w*h-1
        while l<=r:
            i = (l+r)//2
            x = i%w 
            y = i//w
            n = matrix[y][x]
            if n == target:
                return True
            elif n < target:
                l=i+1
            else:
                r=i-1
        return False
