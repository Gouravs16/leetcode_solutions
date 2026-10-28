class Solution:
    def minCost(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        
        # We only need the previous row to compute the current row
        dp = [set() for _ in range(n)]
        dp[0].add(grid[0][0])
        
        # Initialize the first row (can only be reached by moving right)
        for j in range(1, n):
            for val in dp[j-1]:
                dp[j].add(val ^ grid[0][j])
                
        # Process the remaining rows
        for i in range(1, m):
            curr_row = [set() for _ in range(n)]
            
            # The first cell of the new row can only be reached from above
            for val in dp[0]:
                curr_row[0].add(val ^ grid[i][0])
                
            # Process the rest of the cells in the row
            for j in range(1, n):
                
                # Option 1: Move Down from dp[j]
                for val in dp[j]:
                    curr_row[j].add(val ^ grid[i][j])
                    
                # Option 2: Move Right from curr_row[j-1]
                for val in curr_row[j-1]:
                    curr_row[j].add(val ^ grid[i][j])
            
            # Move down to the next row
            dp = curr_row
            
        # The answer is the smallest possible XOR value at the bottom-right cell
        return min(dp[-1])