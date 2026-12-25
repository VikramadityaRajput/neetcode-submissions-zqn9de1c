class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        #maybe we can run a pass of able to reach pacific and atlantic
        #then you AND those results
        #all the elements on border of pacific can reach it, then you do BFS and
        #include all the coordinates that have greater values than the one youre at
        #using a capture helper function
        #and then you do the same thing but for atlantic
        pacific = set()
        atlantic = set()
        rows, cols = len(heights), len(heights[0])

        def flow(r, c, ocean, ph):
            if (r < 0 or r >= rows or c < 0 or c >= cols or (r,c) in ocean or heights[r][c] < ph):
                return
            x = heights[r][c]
            ocean.add((r,c))
            flow(r+1, c, ocean, x)
            flow(r-1,c,ocean, x)
            flow(r,c+1,ocean, x)
            flow(r,c-1,ocean, x)
            
        for c in range(cols):
            flow(0,c,pacific,heights[0][c])
            flow(rows-1,c,atlantic,heights[rows-1][c])
        for r in range(rows):
            flow(r, 0, pacific, heights[r][0])
            flow(r, cols - 1, atlantic, heights[r][cols-1])

        return list(pacific & atlantic)
