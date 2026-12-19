class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(
            [(position[i],speed[i]) for i in range(len(position))],
           key=lambda x: x[0], reverse=True)
        fleets = []

        for c in cars:
            fleets.append(c)
            while len(fleets)> 1:
                p1,s1 = fleets[-1]
                p2,s2 = fleets[-2]
                if s1 <= s2:
                    break
                t = (p1-p2)/(s2-s1)
                new_p = p1+t*s1
                # Merge if they merge in future, but before target
                if new_p <= target:
                    fleets.pop()
                    continue
                break

        return len(fleets)

