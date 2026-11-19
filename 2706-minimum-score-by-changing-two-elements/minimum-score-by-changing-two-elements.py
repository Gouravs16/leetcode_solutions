class Solution:
    def minimizeSum(self, nums: List[int]) -> int:
        nums.sort()
        n = len(nums)
        
        # Option 1: drop two smallest (keep from index 2 to n-1)
        # Option 2: drop two largest (keep from index 0 to n-3)
        # Option 3: drop one smallest and one largest (keep from index 1 to n-2)
        return min(
            nums[n - 1] - nums[2],
            nums[n - 3] - nums[0],
            nums[n - 2] - nums[1],
        )