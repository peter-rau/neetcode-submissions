import math
import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distancesToOrigin = []
        dMap = dict()
        for pt in points:
            x, y = pt
            distance = math.sqrt(x ** 2 + y ** 2)
            if distance in dMap:
                dMap[distance].append(pt)
            else:
                dMap[distance] = [pt]
            heapq.heappush(distancesToOrigin, distance)
        
        count = k
        result = []
        while count > 0:
            distance = heapq.heappop(distancesToOrigin)
            pt = dMap[distance].pop()
            result.append(pt)
            count -= 1

        return result
        