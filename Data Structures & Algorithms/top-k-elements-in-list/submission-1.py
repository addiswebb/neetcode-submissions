class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = defaultdict(int)
        for n in nums:
            counts[n]+=1
        return [ x[0] for x in sorted(counts.items(), key=lambda i: i[1])][-k:]
