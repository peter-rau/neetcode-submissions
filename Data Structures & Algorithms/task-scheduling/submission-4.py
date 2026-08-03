class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        tMap = defaultdict(int)
        
        for i, t in enumerate(tasks):
            tMap[t] += 1

        heapList = []
        for k, v in tMap.items():
            heapq.heappush(heapList, (-v, k))
        
        
        maxFreq, maxTask = heapq.heappop(heapList)
        maxFreq = -maxFreq

        spotsWidth = (maxFreq - 1) * n
        initLength = spotsWidth + maxFreq
        
        otherCount = 0
        while heapList:
            print('initLength: {}'.format(initLength))
            freq, task = heapq.heappop(heapList)
            freq = -freq
            if maxFreq == freq:
                print('freq same')
                initLength += 1
                otherCount += freq - 1
            else:
                otherCount += freq

        if otherCount > spotsWidth:
            print('otherCount: {}'.format(otherCount))
            initLength += otherCount - spotsWidth
        return initLength

"""
A * 2
B * 2
C
D

ABAB

"""
        
        
            

    
        
