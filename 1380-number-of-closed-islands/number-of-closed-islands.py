class Solution:
    def closedIsland(self, grid: list[list[int]]) -> int:
        if not grid or not grid[0]:
            return 0
        
        rows, cols = len(grid), len(grid[0])
        
        # Helper function to sink an island (turn 0s to 1s)
        def dfs(r, c):
            # Base case: out of bounds or water
            if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == 1:
                return
            
            # Mark current cell as visited by turning it to water
            grid[r][c] = 1 
            
            # Explore all 4 directions
            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)
            
        # Step 1: Eliminate all land connected to the boundary
        for r in range(rows):
            for c in [0, cols - 1]: # Left and right boundaries
                if grid[r][c] == 0:
                    dfs(r, c)
                    
        for c in range(cols):
            for r in [0, rows - 1]: # Top and bottom boundaries
                if grid[r][c] == 0:
                    dfs(r, c)
                    
        # Step 2: Count the remaining closed islands
        closed_islands = 0
        for r in range(1, rows - 1):
            for c in range(1, cols - 1):
                if grid[r][c] == 0:
                    dfs(r, c)  # Sink it so we don't count it twice
                    closed_islands += 1
                    
        return closed_islands