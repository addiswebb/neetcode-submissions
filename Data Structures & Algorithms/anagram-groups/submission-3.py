class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        x = defaultdict(list)
        res = []
        for s in strs:
            y = tuple(sorted(s))
            x[y].append(s)
        return list(x.values())