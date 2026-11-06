from typing import List
from collections import defaultdict

class Solution:
    def countServers(self, n: int, logs: List[List[int]], x: int, queries: List[int]) -> List[int]:
        # Sort logs based on the time (index 1)
        logs.sort(key=lambda log: log[1])
        
        # Keep track of the original indices of the queries before sorting
        sorted_queries = sorted([(q, i) for i, q in enumerate(queries)])
        
        ans = [0] * len(queries)
        
        # Sliding window pointers and state
        left = 0
        right = 0
        active_servers = defaultdict(int)
        
        # Iterate through the sorted queries
        for q_time, original_index in sorted_queries:
            # The valid time interval is [q_time - x, q_time]
            min_time = q_time - x
            max_time = q_time
            
            # Expand the window on the right: include all logs that happen at or before max_time
            while right < len(logs) and logs[right][1] <= max_time:
                server_id = logs[right][0]
                active_servers[server_id] += 1
                right += 1
                
            # Shrink the window on the left: remove logs that happened before min_time
            while left < len(logs) and logs[left][1] < min_time:
                server_id = logs[left][0]
                active_servers[server_id] -= 1
                
                # If a server has 0 active requests in the window, remove it to keep len(active_servers) accurate
                if active_servers[server_id] == 0:
                    del active_servers[server_id]
                
                left += 1
                
            # The number of servers that didn't receive a request is total servers - active servers
            ans[original_index] = n - len(active_servers)
            
        return ans