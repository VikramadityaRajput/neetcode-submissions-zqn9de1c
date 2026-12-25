class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if not grid:
            return -1
        if not any(1 in row for row in grid):
            return 0
        rows = len(grid)
        cols = len(grid[-1])
        visited = set() 
        q = deque()
        # you do BFS starting from all the rotten fruits simultaneously
        #and then you take the max value from the matrix
        #you have to check that every cell has a value 
        g = [[-1] * cols for _ in range(rows)]
        #empty grid well fill in 
        def add(r,c):
            if (r < 0 or c < 0 or r >= rows or c >= cols or (r,c) in visited or grid[r][c] == 0):
                return
            else:
                visited.add((r,c))
                q.append([r,c])

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    visited.add((r,c))
                    q.append([r,c])
        dist = 0
        while q:
            for i in range(len(q)):
                r,c = q.popleft()
                g[r][c] = dist

                add(r+1,c)
                add(r,c+1)
                add(r-1,c)
                add(r,c-1)
            dist += 1
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and (r,c) not in visited:
                    return -1
        else:
            return max(max(row) for row in g)

        