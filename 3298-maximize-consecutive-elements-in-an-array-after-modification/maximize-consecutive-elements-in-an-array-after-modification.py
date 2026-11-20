class Solution:
    def maxSelectedElements(self, nums: List[int]) -> int:
         
        nums.sort()
        dp = defaultdict(int)
        ans = 0

        for v in nums:
            dp[v + 1] = max(dp[v + 1], dp[v] + 1)
            dp[v] = max(dp[v], dp[v - 1] + 1)
            ans = max(ans, dp[v], dp[v + 1])

        return ans