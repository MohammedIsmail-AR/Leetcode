class Solution:
    def uniquePathsWithObstacles(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        dp = [[0] * n for _ in range(m)]

        if grid[-1][-1] == 1 or grid[0][0] == 1:
            return 0

        dp[0][0] = 1

        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    dp[r][c] = 0
                    continue

                if r > 0:
                    dp[r][c] += dp[r-1][c]

                if c > 0:
                    dp[r][c] += dp[r][c-1]

        return dp[-1][-1]    