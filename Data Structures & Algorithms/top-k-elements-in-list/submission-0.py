class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nMap = dict()
        for n in nums:
            if n in nMap:
                nMap[n] += 1
            else:
                nMap[n] = 1
        
        tuples = []
        for n, c in nMap.items():
            tuples.append((c, n))
        
        tuples.sort()
        tuples.reverse()

        result = []
        for i in range(k):
            t = tuples.pop(0)
            result.append(t[1])
        
        return result