class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        
        overlapMin = 1001
        overlapMax = -1
        removeStartInd = len(intervals)
        removeEndInd = -1
        for i in range(len(intervals)):
            #interval[i][0] interval[i][1]
            if newInterval[0] <= intervals[i][1] and newInterval[1] >= intervals[i][0]:
                # overlap
                print('OVERLAP: {}, {}'.format(intervals[i], newInterval))
                minimum = min(intervals[i][0], newInterval[0])
                maximun = max(intervals[i][1], newInterval[1])
                if minimum < overlapMin:
                    overlapMin = minimum
                if maximun > overlapMax:
                    overlapMax = maximun
                if i < removeStartInd:
                    removeStartInd = i
                if i > removeEndInd:
                    removeEndInd = i
        
        overlaps = removeStartInd <= removeEndInd
        print('overlaps: {}'.format(overlaps))
        if not overlaps:
            for i in range(0, len(intervals)):
                if intervals[i][0] > newInterval[0]:
                    removeStartInd = i
                    removeEndInd = i
        print('overlapMin: {}'.format(overlapMin))
        print('overlapMax: {}'.format(overlapMax))
        print('removeStartInd: {}'.format(removeStartInd))
        print('removeEndInd: {}'.format(removeEndInd))
        newList = []

        inserted = False
        for i in range(0, len(intervals)):
            if overlaps:
                if removeStartInd <= i <= removeEndInd:
                    if not inserted:
                        newList.append([overlapMin, overlapMax])
                        inserted = True
                else:
                    newList.append(intervals[i])
            else:
                if intervals[i][0] > newInterval[0]:
                    if not inserted:
                        newList.append(newInterval)
                        inserted = True
                newList.append(intervals[i])
        
        if not inserted:
            if overlaps:
                newList.append([overlapMin, overlapMax])
            else:
                newList.append(newInterval)

        return newList
        

            
        
