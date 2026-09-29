class Solution:
    def hasValidPath(self, grid: list[list[str]]) -> bool:
        m, n = len(grid), len(grid[0])
        
        # Optimization: Total length must be even to form valid parentheses
        if (m + n - 1) % 2 != 0:
            return False
            
        memo = set()
        
        def dfs(r, c, balance):
            # Prune if out of bounds or balance goes negative
            if r >= m or c >= n or balance < 0:
                return False
            
            # Update balance based on current cell
            balance += 1 if grid[r][c] == '(' else -1
            
            if balance < 0:
                return False
                
            # If we reach the bottom-right corner
            if r == m - 1 and c == n - 1:
                return balance == 0
                
            # Memoization check
            if (r, c, balance) in memo:
                return False
            memo.add((r, c, balance))
            
            # Move down or right
            return dfs(r + 1, c, balance) or dfs(r, c + 1, balance)
            
        return dfs(0, 0, 0)  