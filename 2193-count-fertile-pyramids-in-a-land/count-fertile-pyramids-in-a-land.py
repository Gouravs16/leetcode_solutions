class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count_directed(mat: list[list[int]]) -> int:
            # dp[r][c] = max pyramid height with apex at (r, c)
            dp = [[0] * n for _ in range(m)]
            total = 0

            for r in range(m - 1, -1, -1):
                for c in range(n):
                    if mat[r][c] == 0:
                        dp[r][c] = 0
                        continue

                    if r + 1 < m and 0 < c < n - 1:
                        dp[r][c] = 1 + min(
                            dp[r + 1][c - 1],
                            dp[r + 1][c],
                            dp[r + 1][c + 1],
                        )
                    else:
                        dp[r][c] = 1

                    # Heights >= 2 have > 1 cell; each height from 2..dp[r][c] is valid
                    if dp[r][c] > 1:
                        total += dp[r][c] - 1

            return total

        pyramids = count_directed(grid)
        inverse_pyramids = count_directed(grid[::-1])
        return pyramids + inverse_pyramids