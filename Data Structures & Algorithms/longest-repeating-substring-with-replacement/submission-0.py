class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        m = {c:0 for c in set(s)}
        longest = 0
        l=r=0
        most_freq = s[r]
        while r < len(s):
            c = s[r]
            if m[most_freq] <= m[c]:
                most_freq = c
            m[c]+=1
            if k < (r-l+1)-m[most_freq]: # Allowed to replace,
                m[s[l]]-=1
                l+=1
            longest = max(r-l+1, longest)
            r+=1
        
        return longest

            
