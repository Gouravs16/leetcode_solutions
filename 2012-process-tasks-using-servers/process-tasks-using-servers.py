import heapq

class Solution:
    def assignTasks(self, servers: list[int], tasks: list[int]) -> list[int]:
        # available_servers stores tuples of (weight, index)
        available_servers = [(weight, i) for i, weight in enumerate(servers)]
        heapq.heapify(available_servers)
        
        # busy_servers stores tuples of (free_time, weight, index)
        busy_servers = []
        
        ans = []
        t = 0 # Current virtual time
        
        for j, task_time in enumerate(tasks):
            # Advance time to the current task's arrival time if we are behind
            t = max(t, j)
            
            # If no available servers, fast-forward time to when the next server frees up
            if not available_servers:
                t = max(t, busy_servers[0][0])
            
            # Free up all servers that have finished their tasks by current time t
            while busy_servers and busy_servers[0][0] <= t:
                free_time, weight, index = heapq.heappop(busy_servers)
                heapq.heappush(available_servers, (weight, index))
            
            # Assign the task to the best available server
            weight, index = heapq.heappop(available_servers)
            ans.append(index)
            
            # Add the server to the busy queue with its new free time
            heapq.heappush(busy_servers, (t + task_time, weight, index))
            
        return ans
        