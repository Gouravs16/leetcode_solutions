
class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # left[i]: length of longest arithmetic subarray ending at i
        left = [1] * n
        left[1] = 2
        ans = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2
            if left[i] > ans:
                ans = left[i]

        # right[i]: length of longest arithmetic subarray starting at i
        right = [1] * n
        right[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2

        for i in range(n):
            # Extend left side by replacing nums[i]
            if i > 0:
                ans = max(ans, left[i - 1] + 1)
            # Extend right side by replacing nums[i]
            if i + 1 < n:
                ans = max(ans, right[i + 1] + 1)

            # Bridge left and right around nums[i]
            if 0 < i < n - 1:
                span = nums[i + 1] - nums[i - 1]
                if span % 2 == 0:
                    diff = span // 2
                    left_len = 1
                    if i >= 2 and nums[i - 1] - nums[i - 2] == diff:
                        left_len = left[i - 1]

                    right_len = 1
                    if i + 2 < n and nums[i + 2] - nums[i + 1] == diff:
                        right_len = right[i + 1]

                    ans = max(ans, left_len + 1 + right_len)

        return ans