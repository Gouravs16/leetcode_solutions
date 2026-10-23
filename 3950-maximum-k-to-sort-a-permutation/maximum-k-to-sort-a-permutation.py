class Solution:
    def sortPermutation(self, nums: list[int]) -> int:
        k = -1 # -1 in two's complement has all bits set to 1
        
        for i, num in enumerate(nums):
            if num != i:
                k &= num
                
        # If k is still -1, no elements were misplaced (array is already sorted)
        return 0 if k == -1 else k