import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        
        heap = []
        count = 0
        for n in nums:
            if count < k:
                heapq.heappush(heap, n)
            else:
                heapq.heappushpop(heap, n)
            count += 1
        
        return heap[0]
        