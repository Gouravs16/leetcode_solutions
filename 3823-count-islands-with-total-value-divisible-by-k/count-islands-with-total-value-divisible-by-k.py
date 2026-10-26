from typing import List

class Solution:
    def countIslands(self, grid: List[List[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])
        valid_islands = 0
        
        # Traverse the entire grid looking for unvisited land (> 0)
        for i in range(m):
            for j in range(n):
                if grid[i][j] > 0:
                    # Found a new island, initialize its sum modulo k
                    island_sum = grid[i][j] % k
                    grid[i][j] = 0  # Mark as visited by sinking the land
                    
                    # Start Iterative DFS
                    stack = [(i, j)]
                    
                    while stack:
                        r, c = stack.pop()
                        
                        # Explore 4 directions: Up, Down, Left, Right
                        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                            nr, nc = r + dr, c + dc
                            
                            # If the neighbor is within bounds and is land
                            if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] > 0:
                                # Add to running modulo sum
                                island_sum = (island_sum + grid[nr][nc]) % k
                                # Mark visited immediately to prevent duplicate stack entries
                                grid[nr][nc] = 0 
                                stack.append((nr, nc))
                                
                    # If the final modulo sum is 0, it's divisible by k
                    if island_sum == 0:
                        valid_islands += 1
                        
        return valid_islands