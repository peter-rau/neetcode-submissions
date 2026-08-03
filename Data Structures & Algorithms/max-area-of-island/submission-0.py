class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rs = len(grid)
        cs = len(grid[0])
        markerMap = dict()

        def recursiveMarking(r, c, marker):
            markerMap[(r, c)] = marker

            # go left
            if c - 1 >= 0:
                if grid[r][c - 1] == 1 and (r, c - 1) not in markerMap:
                    recursiveMarking(r, c - 1, marker)

            # go up
            if r - 1 >= 0:
                if grid[r - 1][c] == 1 and (r - 1, c) not in markerMap:
                    recursiveMarking(r - 1, c, marker)

            # go right
            if c + 1 < cs:
                if grid[r][c + 1] == 1 and (r, c + 1) not in markerMap:
                    recursiveMarking(r, c + 1, marker)

            # go bottom
            if r + 1 < rs:
                    if grid[r + 1][c] == 1 and (r + 1, c) not in markerMap:
                        recursiveMarking(r + 1, c, marker)
        

        
        marker = 0
        for r in range(rs):
            for c in range(cs):
                if grid[r][c] == 1 and (r, c) not in markerMap:
                    recursiveMarking(r, c, marker)
                marker += 1
        
        uniqueMarkings = dict()
        maxArea = 0
        
        for k, v in markerMap.items():
            if v not in uniqueMarkings:
                uniqueMarkings[v] = 1
            else:
                uniqueMarkings[v] += 1
            if uniqueMarkings[v] > maxArea:
                maxArea = uniqueMarkings[v]
        
        return maxArea