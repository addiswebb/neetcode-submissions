class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        answer = [0] * len(temperatures)
        n = [1]
        stack = [temperatures[-1]]
        for i in reversed(range(len(temperatures)-1)):
            prev = temperatures[i+1]
            curr = temperatures[i]
            if curr < prev:
                answer[i] = 1
                n.append(1)
            else:
                ans = 1
                for x in reversed(stack):
                    if curr < x:
                        answer[i] = ans
                        break
                    else:
                        stack.pop()
                        ans+=n.pop()
                n.append(ans if stack else 1)
                if not stack:
                    answer[i] = 0

            stack.append(curr)
        return answer

