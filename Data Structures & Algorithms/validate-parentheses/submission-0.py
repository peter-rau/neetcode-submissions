class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        OPEN = set(['(', '[', '{'])
        CLOSE = set([')', ']', '}'])
        CMAP = {
            ')': '(',
            ']': '[',
            '}': '{',
        }
        for c in s:
            if c in OPEN:
                stack.append(c)
            else:
                if not stack:
                    return False
                last = stack[-1]
                if last != CMAP[c]:
                    return False
                else:
                    stack.pop()
        
        if stack:
            return False
        return True
            
            