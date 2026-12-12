from typing import List

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        M =10**5
        nums.sort()
        max1, max2 = nums[-1], nums[-2]
        min1, min2 = nums[0], nums[1]
        return max(max1*max2*M,min1*min2*M,max1*min1*(-M))