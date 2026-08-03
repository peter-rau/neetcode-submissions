class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix:
            return False

        w = len(matrix[0])
        h = len(matrix)

        totalLen = w * h

        start = 0
        end = totalLen - 1

        def indToCoordinate(ind):
            c = ind % w
            r = ind // w
            return (r, c)
        
        def getValue(ind):
            r, c = indToCoordinate(ind)
            #print('----> r: {}, c: {}'.format(r, c))
            return matrix[r][c]
        
        while start <= end:
            mid = start + ((end - start) // 2)
            #print('--> mid: {}'.format(mid))
            
            midValue = getValue(mid)

            if midValue == target:
                return True
            elif midValue < target:
                start = mid + 1
            else:
                end = mid - 1
        
        return False
            




