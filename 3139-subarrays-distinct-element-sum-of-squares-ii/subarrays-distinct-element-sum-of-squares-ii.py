class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(nums)
        
        # Segment Tree Arrays
        tree_sum = [0] * (4 * n)
        tree_sq_sum = [0] * (4 * n)
        lazy = [0] * (4 * n)
        
        def apply(node, l, r, v):
            length = r - l + 1
            # (x + v)^2 = x^2 + 2vx + v^2
            tree_sq_sum[node] = (tree_sq_sum[node] + 2 * v * tree_sum[node] + v * v * length) % MOD
            # (x + v) = x + v
            tree_sum[node] = (tree_sum[node] + v * length) % MOD
            lazy[node] = (lazy[node] + v) % MOD
            
        def push_down(node, l, r):
            if lazy[node]:
                mid = (l + r) // 2
                apply(2 * node, l, mid, lazy[node])
                apply(2 * node + 1, mid + 1, r, lazy[node])
                lazy[node] = 0
                
        def update(node, l, r, ql, qr, v):
            if ql <= l and r <= qr:
                apply(node, l, r, v)
                return
            push_down(node, l, r)
            mid = (l + r) // 2
            if ql <= mid:
                update(2 * node, l, mid, ql, qr, v)
            if qr > mid:
                update(2 * node + 1, mid + 1, r, ql, qr, v)
            
            tree_sum[node] = (tree_sum[2 * node] + tree_sum[2 * node + 1]) % MOD
            tree_sq_sum[node] = (tree_sq_sum[2 * node] + tree_sq_sum[2 * node + 1]) % MOD

        last_pos = {}
        ans = 0
        
        for i, num in enumerate(nums):
            # Find the starting point where `num` contributes to new distinct values
            start_idx = last_pos.get(num, -1) + 1
            
            # Update the segment tree for ranges affected by the new distinct element
            update(1, 0, n - 1, start_idx, i, 1)
            
            # Record the latest position of the current element
            last_pos[num] = i
            
            # Accumulate the total square sum at the root of the tree
            ans = (ans + tree_sq_sum[1]) % MOD
            
        return ans