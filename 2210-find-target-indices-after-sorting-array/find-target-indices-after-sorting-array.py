class Solution:
    def targetIndices(self, nums: list[int], target: int) -> list[int]:
        nums.sort()
        
        # Enumerate through the sorted array to find matching indices
        return [i for i, num in enumerate(nums) if num == target]