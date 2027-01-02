class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        x = dict()
        for s in strs:
            # y = "".join(sorted(list(s)))
            z = [0]*26
            for i in range(len(s)):
                i = ord(s[i]) - ord('a')
                z[i]+=1

            z = tuple(z) 
            if z not in x:
                x[z] = []
            x[z].append(s)
            
            # print(y)
        return list(x.values())