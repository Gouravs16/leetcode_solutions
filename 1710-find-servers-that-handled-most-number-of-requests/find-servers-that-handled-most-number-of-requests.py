import heapq

class Solution:
    def busiestServers(self, k: int, arrival: list[int], load: list[int]) -> list[int]:
        # Min-heap to store available servers. Initially all are available (0 to k-1).
        free = list(range(k))
        heapq.heapify(free)
        
        # Min-heap to store busy servers as tuples: (free_time, server_id)
        busy = []
        
        # Array to track how many requests each server handled
        handled = [0] * k
        
        for i, (t, d) in enumerate(zip(arrival, load)):
            # 1. Release servers whose tasks are done by the current time 't'
            while busy and busy[0][0] <= t:
                _, server = heapq.heappop(busy)
                
                # Calculate virtual ID to handle circular wrap-around smoothly
                virtual_id = i + (server - i) % k
                heapq.heappush(free, virtual_id)
            
            # 2. Assign the current request to the next available server (if any)
            if free:
                # Pop the server with the smallest virtual ID
                virtual_server = heapq.heappop(free)
                actual_server = virtual_server % k
                
                # Mark this server as busy until time (t + d)
                heapq.heappush(busy, (t + d, actual_server))
                handled[actual_server] += 1
                
        # 3. Identify all servers that handled the maximum number of requests
        max_requests = max(handled)
        return [i for i, count in enumerate(handled) if count == max_requests]