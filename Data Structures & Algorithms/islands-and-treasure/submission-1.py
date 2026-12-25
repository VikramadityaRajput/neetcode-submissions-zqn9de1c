class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        #run bfs from every gate and update with the min 
        #need a visited set
        #just add all the neightbors of a trasure to the queue and run bfs
        rows, cols = len(grid), len(grid[0])
        visited = set()
        q = deque()
        def add(r, c):
            if (r < 0 or c < 0 or r >= rows or c >= cols or (r,c) in visited or grid[r][c] == -1):
                return #basically any invalid values
            else:
                visited.add((r, c)) #add to set and queue it up
                q.append([r, c])
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0: #initializin all the treasure cells into the queue and set
                    q.append([r, c])
                    visited.add((r,c))
        dist = 0
        while q: #BFS
            for i in range(len(q)):
                r, c = q.popleft()
                grid[r][c] = dist

                add(r+1, c)
                add(r, c+1)
                add(r-1, c)
                add(r, c-1)
            dist += 1