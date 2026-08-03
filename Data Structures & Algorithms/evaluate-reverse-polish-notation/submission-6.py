class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        OPERATIONS = set(['+', '-', '*', '/'])

        stack = []
        for t in tokens:
            if t not in OPERATIONS:
                stack.append(int(t))
            else:
                rhs = stack.pop()
                lhs = stack.pop()
                print('LHS: {}, RHS: {}, OP: {}'.format(lhs, rhs, t))

                if t == '+':
                    lhs = lhs + rhs
                elif t == '-':
                    lhs = lhs - rhs
                elif t == '*':
                    lhs = lhs * rhs
                else:
                    neg = True if lhs * rhs < 0 else False
                    lhs = abs(lhs) // abs(rhs)
                    lhs = -lhs if neg else lhs
                
                stack.append(lhs)

        return stack.pop()
