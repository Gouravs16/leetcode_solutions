from collections import deque
from typing import List

class Solution:
    # Changed from minimumOperations to minOperations
    def minOperations(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return 0
        
        # Determine if nums is an Ascending Cyclic (S_i) or Descending Cyclic (D_i)
        is_S = True
        is_D = True
        
        for i in range(1, n):
            if (nums[i] - nums[i-1]) % n != 1:
                is_S = False
            if (nums[i-1] - nums[i]) % n != 1:
                is_D = False
                
        if not is_S and not is_D:
            return -1
            
        start_state = None
        if is_S:
            start_state = ("S", nums[0])
        else:
            start_state = ("D", nums[0])
            
        dist = [-1] * (2 * n)
        
        def state_to_idx(type_str, val):
            return val if type_str == "S" else val + n
            
        start_idx = state_to_idx(start_state[0], start_state[1])
        dist[start_idx] = 0
        queue = deque([start_idx])
        
        target_idx = state_to_idx("S", 0)
        
        while queue:
            curr = queue.popleft()
            
            if curr == target_idx:
                return dist[curr]
                
            is_curr_S = (curr < n)
            val = curr if is_curr_S else curr - n
            
            # Transition 1: Rotate Left
            if is_curr_S:
                nxt_L = state_to_idx("S", (val + 1) % n)
            else:
                nxt_L = state_to_idx("D", (val - 1) % n)
                
            if dist[nxt_L] == -1:
                dist[nxt_L] = dist[curr] + 1
                queue.append(nxt_L)
                
            # Transition 2: Reverse
            if is_curr_S:
                nxt_R = state_to_idx("D", (val - 1) % n)
            else:
                nxt_R = state_to_idx("S", (val + 1) % n)
                
            if dist[nxt_R] == -1:
                dist[nxt_R] = dist[curr] + 1
                queue.append(nxt_R)
                
        return -1