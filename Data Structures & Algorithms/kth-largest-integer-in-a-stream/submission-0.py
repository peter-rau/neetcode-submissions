class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.heapList = [n for n in nums]
        self.heapList.sort()
        self.kth = k

    def add(self, val: int) -> int:
        self.heapList.append(val)
        print(self.heapList)
        self.heapList.sort()
        return self.heapList[len(self.heapList) - self.kth]
