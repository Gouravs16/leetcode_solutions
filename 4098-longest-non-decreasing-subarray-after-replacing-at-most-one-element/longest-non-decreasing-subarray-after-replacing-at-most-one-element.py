class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        pref = [1] * n
        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                pref[i] = pref[i - 1] + 1

        suff = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                suff[i] = suff[i + 1] + 1

        # Best without bridging two separate segments across a middle index
        max_run = max(pref)
        ans = min(n, max_run + 1)

        # Try replacing nums[i] as a bridge or extension point
        for i in range(1, n - 1):
            ans = max(ans, pref[i - 1] + 1, suff[i + 1] + 1)
            if nums[i - 1] <= nums[i + 1]:
                ans = max(ans, pref[i - 1] + 1 + suff[i + 1])

        return ans