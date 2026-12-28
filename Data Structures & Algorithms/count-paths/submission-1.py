class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[1] * (n+1) for _ in range(m+1)]
        #the given position in dp is the amount of paths u have to get from 1,1 to (m,n)
        #the path for a given position is the number of paths to the position both above it and below it
        for i in range (2,m+1,1):
            for j in range(2,n+1,1):
                dp[i][j] = dp[i-1][j]+dp[i][j-1]
        return dp[m][n]