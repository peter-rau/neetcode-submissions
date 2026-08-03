class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = 2147483647

        rs = len(grid)
        cs = len(grid[0])

        def dfs(r, c, distance):
            if grid[r][c] == -1:
                return

            if distance < grid[r][c] or grid[r][c] == 0:
                print('DFS: {}, {}, val: {}, distance: {}'.format(r, c, grid[r][c], distance))
                grid[r][c] = distance
            
                # left
                if c - 1 >= 0 and grid[r][c - 1] not in [-1, 0]:
                    dfs(r, c - 1, distance + 1)

                # right
                if c + 1 < cs and grid[r][c + 1] not in [-1, 0]:
                    dfs(r, c + 1, distance + 1)

                # top
                if r - 1 >= 0 and grid[r - 1][c] not in [-1, 0]:
                    dfs(r - 1, c, distance + 1)

                # bottom
                if r + 1 < rs and grid[r + 1][c] not in [-1, 0]:
                    dfs(r + 1, c, distance + 1)

        for r in range(rs):
            for c in range(cs):
                if grid[r][c] == 0:
                    print('Chest: {}, {}'.format(r, c))
                    dfs(r, c, 0)
