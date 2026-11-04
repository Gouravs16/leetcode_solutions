import heapq
from collections import defaultdict

class Solution:
    def minOperations(self, nums: list[int], x: int, k: int) -> int:
        n = len(nums)
        window_cost = [0] * n
        
        # Two Heaps for dynamic median
        # max_heap for left half (stores negative values)
        # min_heap for right half
        max_heap = []
        min_heap = []
        
        sum_left = 0
        sum_right = 0
        left_size_target = (x + 1) // 2
        right_size_target = x - left_size_target
        
        left_count = 0
        right_count = 0
        
        delayed = defaultdict(int)

        def clean_heap(heap, is_max_heap):
            while heap:
                val = -heap[0] if is_max_heap else heap[0]
                if delayed[val] > 0:
                    delayed[val] -= 1
                    heapq.heappop(heap)
                else:
                    break

        def add_num(num):
            nonlocal sum_left, sum_right, left_count, right_count
            if not max_heap or num <= -max_heap[0]:
                heapq.heappush(max_heap, -num)
                sum_left += num
                left_count += 1
            else:
                heapq.heappush(min_heap, num)
                sum_right += num
                right_count += 1
            rebalance()

        def remove_num(num):
            nonlocal sum_left, sum_right, left_count, right_count
            delayed[num] += 1
            if max_heap and num <= -max_heap[0]:
                sum_left -= num
                left_count -= 1
                if num == -max_heap[0]:
                    clean_heap(max_heap, True)
            else:
                sum_right -= num
                right_count -= 1
                if min_heap and num == min_heap[0]:
                    clean_heap(min_heap, False)
            rebalance()

        def rebalance():
            nonlocal sum_left, sum_right, left_count, right_count
            while left_count > left_size_target:
                clean_heap(max_heap, True)
                val = -heapq.heappop(max_heap)
                sum_left -= val
                sum_right += val
                left_count -= 1
                right_count += 1
                heapq.heappush(min_heap, val)
                
            while left_count < left_size_target and min_heap:
                clean_heap(min_heap, False)
                val = heapq.heappop(min_heap)
                sum_right -= val
                sum_left += val
                right_count -= 1
                left_count += 1
                heapq.heappush(max_heap, -val)

            clean_heap(max_heap, True)
            clean_heap(min_heap, False)

        for i in range(n):
            add_num(nums[i])
            if i >= x:
                remove_num(nums[i - x])
                
            if i >= x - 1:
                clean_heap(max_heap, True)
                median = -max_heap[0]
                cost = (left_count * median - sum_left) + (sum_right - right_count * median)
                window_cost[i] = cost

        # DP array: dp[i][j] -> min cost using first i elements to pick j windows
        dp = [[float('inf')] * (k + 1) for _ in range(n + 1)]
        for i in range(n + 1):
            dp[i][0] = 0

        for j in range(1, k + 1):
            for i in range(1, n + 1):
                dp[i][j] = dp[i - 1][j]
                if i >= x:
                    dp[i][j] = min(dp[i][j], dp[i - x][j - 1] + window_cost[i - 1])

        return dp[n][k]