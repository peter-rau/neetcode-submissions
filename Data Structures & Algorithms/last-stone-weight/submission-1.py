import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        if not stones:
            return 0
        if len(stones) == 1:
            return stones[0]

        heapStones = []

        for s in stones:
            heapq.heappush(heapStones, -s)

        while len(heapStones) > 1:
            x = -heapq.heappop(heapStones)
            y = -heapq.heappop(heapStones)

            if x == y:
                continue
            else:
                diff = abs(x - y)
                heapq.heappush(heapStones, -diff)
            
        return -heapStones[0] if heapStones else 0
        