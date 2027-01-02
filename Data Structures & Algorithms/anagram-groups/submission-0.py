class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        x = dict()
        for s in strs:
            y = "".join(sorted(list(s)))
            if y not in x:
                x[y] = []
            x[y].append(s)
            
            # print(y)
        return list(x.values())