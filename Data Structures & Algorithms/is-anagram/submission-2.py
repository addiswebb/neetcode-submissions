class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        chars = [0] *26
        for c in s:
            i = ord(c)-ord('a')
            chars[i]+=1
        print(chars)
        
        for c in t:
            i = ord(c)-ord('a')
            chars[i]-=1 
            if chars[i] < 0:
                return False
        for c in chars:
            if c != 0:
                return False

        return True