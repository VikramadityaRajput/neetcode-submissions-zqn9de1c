class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        #store the result in a 2x2 dp matrix
        #the longest path for a point is 1 + max of the adjacents
        rows, cols = len(matrix), len(matrix[0])
        memo = {}
        # i think we use a nested for loop and call dfs on every position
        def dfs(i, j):
            #exit condition
            if (i, j) in memo: #save the extra work and just use the cached result
                return memo[(i,j)]
            res = 1
            if i + 1 < rows and matrix[i][j] < matrix[i+1][j]: # go in all 4 directions
                res = max(res, 1 + dfs(i + 1, j))
            if j + 1 < cols and matrix[i][j] < matrix[i][j+1]:
                res = max(res, 1 + dfs(i, j + 1))
            if i - 1 >= 0 and matrix[i][j] < matrix[i-1][j]:
                res = max(res, 1 + dfs(i - 1, j))
            if j - 1 >= 0 and matrix[i][j] < matrix[i][j-1]:
                res = max(res, 1 + dfs(i, j - 1))

            memo[(i,j)] = res
            return res

        for i in range(rows): #call it from every point
            for j in range(cols):
                dfs(i, j)
        #and then get the max of the items
        return max(memo.values())



