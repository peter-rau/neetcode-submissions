class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rs = len(grid)
        cs = len(grid[0])
        queue = deque()

        fresh = 0
        for r in range(rs):
            for c in range(cs):
                if grid[r][c] == 2:
                    queue.append((r, c, 0))
                if grid[r][c] == 1:
                    fresh += 1
        
        minutes = 0
        while queue:
            cR, cC, time = queue.popleft()
            directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
            for dR, dC in directions:
                nR = cR + dR
                nC = cC + dC
                if 0 <= nR < rs and 0 <= nC < cs and grid[nR][nC] == 1:
                    queue.append((nR, nC, time + 1))
                    grid[nR][nC] = 2
                    fresh -= 1          
                    minutes = time + 1

        return minutes if fresh == 0 else -1

