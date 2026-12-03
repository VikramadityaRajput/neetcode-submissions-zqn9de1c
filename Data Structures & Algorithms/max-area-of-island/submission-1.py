class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0
        rows = len(grid)
        cols = len(grid[0])
        visited = set()

        def dfs(r, c):
            #out of bounds check to start off
            if (r < 0 or r == rows or c < 0 or c == cols or grid[r][c]==0 or (r,c) in visited):
                return 0
            visited.add((r,c))
            #now we know we're at land and its new
            return (1 + dfs(r+1, c) + dfs(r-1, c) + dfs(r, c+1) + dfs(r, c-1)) #explore all 4 directions
        res = 0
        for r in range(rows):
            for c in range(cols):
                res = max(res, dfs(r,c))
                #call it at every position, which calls itself at max 4 times
                #this makes it O(5*m*n) for time complexity which simplifies to O(m*n)
        return res
            
            
        