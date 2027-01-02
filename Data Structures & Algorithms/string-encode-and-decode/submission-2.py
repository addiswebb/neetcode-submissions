class Solution:
    def encode(self, strs: List[str]) -> str:
        e =""
        for s in strs:
            e += str(len(s))+"%"+s
        return e
    def decode(self, s: str) -> List[str]:
        i=0
        d = []
        e = ""
        while i < len(s):
            n = 0
            while s[i] != "%":
                n*=10
                n+=int(s[i])
                i+=1
            i+=1 # skip %
            for _ in range(n): # Read n char
                e+=s[i]
                i+=1
            d.append(e)
            e=""

        return d
                
