import sys

# Increase recursion depth for deep trees
sys.setrecursionlimit(200000)

class Solution:
    def palindromePath(self, n: int, edges: list[list[int]], s: str, queries: list[str]) -> list[bool]:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        # Binary Lifting setup for LCA
        LOG = 16
        up = [[0] * LOG for _ in range(n)]
        depth = [0] * n
        tin = [0] * n
        tout = [0] * n
        timer = 0
        root_path_mask = [0] * n
        
        # Convert characters to 26-bit masks
        s_chars = [1 << (ord(c) - ord('a')) for c in s]
        
        def dfs(u, p, d, curr_mask):
            nonlocal timer
            timer += 1
            tin[u] = timer
            depth[u] = d
            up[u][0] = p
            root_path_mask[u] = curr_mask ^ s_chars[u]
            
            for i in range(1, LOG):
                up[u][i] = up[up[u][i - 1]][i - 1]
                
            for v in adj[u]:
                if v != p:
                    dfs(v, u, d + 1, root_path_mask[u])
                    
            tout[u] = timer

        dfs(0, 0, 0, 0)
        
        # LCA Function
        def get_lca(u, v):
            if depth[u] < depth[v]:
                u, v = v, u
            
            diff = depth[u] - depth[v]
            for i in range(LOG):
                if (diff >> i) & 1:
                    u = up[u][i]
                    
            if u == v:
                return u
                
            for i in range(LOG - 1, -1, -1):
                if up[u][i] != up[v][i]:
                    u = up[u][i]
                    v = up[v][i]
                    
            return up[u][0]

        # Fenwick Tree (BIT) for range updates via point queries
        bit = [0] * (n + 2)
        
        def bit_update(idx, val):
            while idx <= n:
                bit[idx] ^= val
                idx += idx & (-idx)
                
        def range_update(l, r, val):
            bit_update(l, val)
            bit_update(r + 1, val)
            
        def point_query(idx):
            res = 0
            while idx > 0:
                res ^= bit[idx]
                idx -= idx & (-idx)
            return res

        def get_path_mask(u):
            return root_path_mask[u] ^ point_query(tin[u])

        answer = []
        
        for q in queries:
            parts = q.split()
            if parts[0] == "update":
                u = int(parts[1])
                new_c = parts[2]
                new_mask = 1 << (ord(new_c) - ord('a'))
                diff_mask = s_chars[u] ^ new_mask
                
                if diff_mask != 0:
                    s_chars[u] = new_mask
                    # Update all nodes in subtree of u
                    range_update(tin[u], tout[u], diff_mask)
                    
            else:  # "query"
                u = int(parts[1])
                v = int(parts[2])
                lca = get_lca(u, v)
                
                path_u = get_path_mask(u)
                path_v = get_path_mask(v)
                lca_char_mask = s_chars[u] if u == lca else (s_chars[v] if v == lca else s_chars[lca])
                
                # Full path mask from u to v inclusive
                path_mask = path_u ^ path_v ^ lca_char_mask
                
                # Check if at most one bit is set
                is_palindrome = (path_mask == 0) or ((path_mask & (path_mask - 1)) == 0)
                answer.append(is_palindrome)
                
        return answer