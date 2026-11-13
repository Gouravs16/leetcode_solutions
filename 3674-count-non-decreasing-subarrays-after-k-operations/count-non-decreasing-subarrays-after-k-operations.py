from collections import deque
from typing import List

class Solution:
    def countNonDecreasingSubarrays(self, nums: List[int], k: int) -> int:
        n = len(nums)
        ans = 0
        total_cost = 0
        
        # Deque will store lists of [modified_value, count_of_elements]
        dq = deque()
        R = n - 1
        
        # Traverse the array from right to left
        for L in range(n - 1, -1, -1):
            val = nums[L]
            count = 1
            
            # If the current number is greater than the running maximums to its right,
            # it acts as a bottleneck forcing those elements to be incremented to `val`.
            while dq and dq[0][0] < val:
                popped_val, popped_count = dq.popleft()
                # Increase the total cost by the difference in height 
                # multiplied by the number of elements affected.
                total_cost += (val - popped_val) * popped_count
                count += popped_count
                
            dq.appendleft([val, count])
            
            # If operations exceed k, shrink the window from the right side (R)
            while total_cost > k:
                # The modified value of nums[R] is the value in the block at the back of the deque
                removed_val = dq[-1][0]
                cost_of_R = removed_val - nums[R]
                
                total_cost -= cost_of_R
                dq[-1][1] -= 1
                
                if dq[-1][1] == 0:
                    dq.pop()
                    
                R -= 1
                
            # All subarrays starting at L and ending between L and R are valid
            ans += (R - L + 1)
            
        return ans