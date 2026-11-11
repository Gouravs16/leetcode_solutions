from typing import List

class Solution:
    def climbStairs(self, n: int, costs: List[int]) -> int:
        # prev1, prev2, and prev3 represent dp[i-1], dp[i-2], and dp[i-3] respectively
        # We start at step 0 where the cost is 0, so initialize all to 0
        prev3, prev2, prev1 = 0, 0, 0
        
        for i in range(1, n + 1):
            # Calculate the minimum cost to jump to the current step i
            min_jump_cost = prev1 + 1
            if i >= 2:
                min_jump_cost = min(min_jump_cost, prev2 + 4)
            if i >= 3:
                min_jump_cost = min(min_jump_cost, prev3 + 9)
                
            # Total cost to reach step i
            curr = costs[i - 1] + min_jump_cost
            
            # Shift the variables forward for the next iteration
            prev3 = prev2
            prev2 = prev1
            prev1 = curr
            
        return prev1