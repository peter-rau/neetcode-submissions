class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rs = len(heights)
        cs = len(heights[0])
        hMap = dict()
    
        def dfs(paths, r, c):
            if r < 0 or c < 0:
                return ["P"]
            if r >= rs or c >= cs:
                return ["A"]
            
            if paths:
                prevR, prevC = paths[-1]
                if heights[r][c] > heights[prevR][prevC]:
                    return [None]
            
            if (r, c) in hMap:
                return hMap[(r, c)]

            if len(paths) >= rs * cs:
                return

            oceans = []
            
            directions = [(0, -1), (-1, 0), (0, 1), (1, 0)]
            for rd, cd in directions:
                nr = r + rd
                nc = c + cd
                if (nr, nc) not in paths:
                    paths.append((r, c))
                    oceans.extend(dfs(paths, nr, nc))
                    paths.pop()

            oceans = list(set([o for o in oceans if o]))
            return oceans
        
        result = []
        for r in range(rs):
            for c in range(cs):
                oceans = dfs([], r, c)
                if len(oceans) == 2:
                    result.append([r, c])
                    hMap[(r, c)] = oceans
        
        return result
        
