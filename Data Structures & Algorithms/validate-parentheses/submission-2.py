class Solution:
    # Time: O(?)
    # Space: O(?)

    def isValid(self, s: str) -> bool:
        stack = []
        def type(c: str)->int:
            match c:
                case '{':
                    return 1
                case '[':
                    return 1
                case '(':
                    return 1
                case '}':
                    return -1
                case ']':
                    return -1
                case ')':
                    return -1
                case _:
                    return 0

        map = {'{':'}','[':']','(':')'}

        for c in s:
            t = type(c)
            if t == 1:
                stack.append(c)
            elif t == -1:
                if len(stack) > 0 and map[stack[-1]] == c:
                    stack.pop()
                else:
                    return False

        return len(stack) == 0
