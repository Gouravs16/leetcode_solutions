import heapq
from typing import List

class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], labels: str, k: k) -> int:
        # Build adjacency list
        adj = [[] for _ in range(n)]
        for u, v, w in edges:
            adj[u].append((v, w))
            
        # dist[u][cnt] will store the minimum distance to reach node u
        # with `cnt` consecutive identical characters ending at node u.
        # Initialize with infinity.
        INF = float('inf')
        dist = [[INF] * (k + 1) for _ in range(n)]
        
        # Priority queue stores tuples of (current_dist, u, count)
        pq = [(0, 0, 1)]
        dist[0][1] = 0
        
        while pq:
            d, u, cnt = heapq.heappop(pq)
            
            # If we found a shorter path to (u, cnt) already, skip
            if d > dist[u][cnt]:
                continue
                
            # Early stopping if we reached the target node n - 1
            if u == n - 1:
                return d
                
            for v, w in adj[u]:
                next_cnt = cnt + 1 if labels[u] == labels[v] else 1
                
                # Check constraint: consecutive count must not exceed k
                if next_cnt <= k and d + w < dist[v][next_cnt]:
                    dist[v][next_cnt] = d + w
                    heapq.heappush(pq, (d + w, v, next_cnt))
                    
        return -1