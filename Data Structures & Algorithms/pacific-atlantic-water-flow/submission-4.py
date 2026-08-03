class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pacificEdgeNodes = set()
        atlanticEdgeNodes = set()

        rs = len(heights)
        cs = len(heights[0])

        for c in range(cs):
            pacificEdgeNodes.add((0, c))
            atlanticEdgeNodes.add((rs - 1, c))
        
        for r in range(rs):
            pacificEdgeNodes.add((r, 0))
            atlanticEdgeNodes.add((r, cs - 1))

        def dfs(r, c, oceanSets, level):
            if (r, c) in oceanSets:
                return

            oceanSets.add((r, c))
            directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]
            for dr, dc in directions:
                nr = r + dr
                nc = c + dc
                if 0 <= nr < rs and 0 <= nc < cs:
                    if heights[r][c] <= heights[nr][nc]:
                        dfs(nr, nc, oceanSets, level + 1)
                    
        pacificSets = set()
        atlanticSets = set()

        for pr, pc in list(pacificEdgeNodes):
            dfs(pr, pc, pacificSets, 0)

        for ar, ac in list(atlanticEdgeNodes):
            dfs(ar, ac, atlanticSets, 0)

        return list(pacificSets & atlanticSets)

        
