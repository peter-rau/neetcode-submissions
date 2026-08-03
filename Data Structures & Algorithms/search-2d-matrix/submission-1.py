class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix:
            return False

        numRows = len(matrix)
        numCols = len(matrix[0])

        def indToPoint(ind):
            return (ind // numCols, ind % numCols)
        
        startInd = 0
        endInd = numRows * numCols - 1

        while startInd <= endInd:
            pivot = startInd + (endInd - startInd) // 2

            r, c = indToPoint(pivot)
            if target == matrix[r][c]:
                return True
            elif target > matrix[r][c]:
                startInd = pivot + 1
            else:
                endInd = pivot - 1
        
        return False
        

            




