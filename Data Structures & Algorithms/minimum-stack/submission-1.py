class MinStack:

    def __init__(self):
        self.stack = []
        self.minStack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.minStack:
            self.minStack.append(val)
        else:
            if val < self.minStack[-1]:
                self.minStack.append(val)
            else:
                self.minStack.append(self.minStack[-1])

    def pop(self) -> None:
        self.stack.pop()
        self.minStack.pop()

        

    def top(self) -> int:
        if self.stack:
            return self.stack[-1]
        else:
            None
        

    def getMin(self) -> int:
        if self.minStack:
            return self.minStack[-1]
        else:
            return None
    
    """

    [-2, 0, -3]

    [-2, 0]

    [-2, 0, 2]

    [-2, 0, 2, -4]

    [-2, 0, 2,-4, 3]

    [-2, 0, 2, -4]

    [-2, 0, 2]

    [-2, 0]


    """
