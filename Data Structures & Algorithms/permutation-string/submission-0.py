class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        f1 = [0] *26
        a = ord('a')
        for c in s1:
            f1[ord(c)-a]+=1

        f2 = [0] *26
        l=r=0
        while r < len(s2):
            f2[ord(s2[r])-a]+=1 
            if r-l+1 == len(s1): # len(w) == len(s1)
                good=True
                for i in range(26): # compare freq sets
                    if f1[i] != f2[i]: # if any difference
                        f2[ord(s2[l])-a]-=1
                        l+=1
                        good=False
                        break

                if good:
                    return True
            r+=1
        return False
