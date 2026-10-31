class Solution:
    def uniquePaths(self, grid: list[list[int]]) -> int:
        MOD = 10**9 + 7
        m, n = len(grid), len(grid[0])
        
        # Precompute jump targets for moving Right (0) and Down (1) from any cell (r, c)
        # go_right[r][c] stores (next_r, next_c) if we move RIGHT from (r, c)
        # go_down[r][c] stores (next_r, next_c) if we move DOWN from (r, c)
        
        go_right = [[None] * n for _ in range(m)]
        go_down = [[None] * n for _ in range(m)]
        
        # Compute from bottom-right to top-left (backward propagation)
        for r in range(m - 1, -1, -1):
            for c in range(n - 1, -1, -1):
                # 1. Moving Right from (r, c)
                nr, nc = r, c + 1
                if nc < n:
                    if grid[nr][nc] == 0:
                        go_right[r][c] = (nr, nc)
                    else:
                        # Attempting to enter mirror at (r, c+1) reflects DOWN to (r+1, c+1)
                        # direction becomes DOWN, so follow go_down from (r, c+1) if mirror continues
                        go_right[r][c] = go_down[nr][nc]
                
                # 2. Moving Down from (r, c)
                nr, nc = r + 1, c
                if nr < m:
                    if grid[nr][nc] == 0:
                        go_down[r][c] = (nr, nc)
                    else:
                        # Attempting to enter mirror at (r+1, c) reflects RIGHT to (r+1, c+1)
                        # direction becomes RIGHT, so follow go_right from (r+1, c) if mirror continues
                        go_down[r][c] = go_right[nr][nc]
        
        # DP array to count unique paths
        dp = [[0] * n for _ in range(m)]
        dp[0][0] = 1
        
        for r in range(m):
            for c in range(n):
                if dp[r][c] == 0 or grid[r][c] == 1:
                    continue
                
                # Try moving Right
                nxt_r = go_right[r][c]
                if nxt_r is not None:
                    tr, tc = nxt_r
                    dp[tr][tc] = (dp[tr][tc] + dp[r][c]) % MOD
                
                # Try moving Down
                nxt_d = go_down[r][c]
                if nxt_d is not None:
                    tr, tc = nxt_d
                    dp[tr][tc] = (dp[tr][tc] + dp[r][c]) % MOD
        
        return dp[m - 1][n - 1]