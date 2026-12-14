class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        n, m = len(grid), len(grid[0])
        dp = [[-1] * m for _ in range(n)]
        res = 0

        for i in range(n - 1, -1, -1):
            for j in range(m - 1,-1,-1):
                if grid[i][j] == 1:
                    if i == n-1 or j == 0 or j == m-1: 
                        dp[i][j] = 0
                    else: 
                        dp[i][j] = min(dp[i + 1][j - 1], dp[i + 1][j], dp[i + 1][j + 1]) + 1
                    res += dp[i][j] 

        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    if i == 0 or j == 0 or j == m - 1:
                        dp[i][j] = 0
                    else: 
                        dp[i][j] = min(dp[i - 1][j - 1], dp[i - 1][j], dp[i - 1][j +1]) + 1
                    res += dp[i][j]

        return res