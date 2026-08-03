class DynamicArray:
    
    def __init__(self, capacity: int):
        self.array = []
        self.size = capacity
        self.currentSize = 0

    def get(self, i: int) -> int:
        return self.array[i]

    def set(self, i: int, n: int) -> None:
        self.array[i] = n

    def pushback(self, n: int) -> None:
        if self.currentSize >= self.size:
            self.resize()
        self.currentSize += 1
        self.array.append(n)

    def popback(self) -> int:
        if self.currentSize > 0:
            self.currentSize -= 1
            return self.array.pop()
        return None

    def resize(self) -> None:
        self.size = self.size * 2

    def getSize(self) -> int:
        return self.currentSize
    
    def getCapacity(self) -> int:
        return self.size