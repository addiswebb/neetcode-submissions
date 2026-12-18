class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        eq_stack = []
        def op(a,b,o)->int:
            match o:
                case '+':
                    return a+b
                case '-':
                    return a-b
                case '*':
                    return a*b
                case '/':
                    return int(a/b)
                case _:
                    return 0

        for t in tokens:
            eq_stack.append(t)
            if t in ['+','-','*','/']:
                a,b,o = eq_stack[-3:]
                eq_stack.pop()
                eq_stack.pop()
                eq_stack[-1] = op(int(a),int(b),o)

        return int(eq_stack[0])
