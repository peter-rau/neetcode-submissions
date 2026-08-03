import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.heapList = []
        self.kth = k
        for n in nums:
            self.add(n)

    def add(self, val: int) -> int:
        if len(self.heapList) < self.kth:
            self.heapList.append(val)
        else:
            if val > self.heapList[0]:
                self.heapList[0] = val
        heapq.heapify(self.heapList)
        return self.heapList[0] if self.heapList else None


