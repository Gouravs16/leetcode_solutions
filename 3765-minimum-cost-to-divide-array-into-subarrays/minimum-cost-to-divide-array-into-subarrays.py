from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]

        suff_cost = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            suff_cost[i] = suff_cost[i + 1] + cost[i]

        # dp[i] = min cost for suffix [i..n-1] using the suffix-penalty trick
        dp = [0] * (n + 1)
        INF = 10**30

        for i in range(n - 1, -1, -1):
            best = INF
            for j in range(i, n):
                sub_cost = pref_cost[j + 1] - pref_cost[i]
                cur = (
                    pref_nums[j + 1] * sub_cost
                    + k * suff_cost[j + 1]
                    + dp[j + 1]
                )
                if cur < best:
                    best = cur
            dp[i] = best

        return dp[0] + k * suff_cost[0]