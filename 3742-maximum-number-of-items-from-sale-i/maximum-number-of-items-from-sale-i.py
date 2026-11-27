from typing import List


class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        bonus = [0] * n

        for i in range(n):
            fi = items[i][0]
            cnt = 0
            for j in range(n):
                if i != j and items[j][0] % fi == 0:
                    cnt += 1
            bonus[i] = cnt

        dp = [0] * (budget + 1)

        for i in range(n):
            price = items[i][1]
            if price > budget:
                continue

            first_gain = 1 + bonus[i]

            # 1) First copy (0/1 transition): grants 1 purchased + bonus[i] free items
            for b in range(budget, price - 1, -1):
                if dp[b - price] + first_gain > dp[b]:
                    dp[b] = dp[b - price] + first_gain

            # 2) Additional copies (unbounded transition): 1 copy per extra purchase
            for b in range(price, budget + 1):
                if dp[b - price] + 1 > dp[b]:
                    dp[b] = dp[b - price] + 1

        return max(dp)