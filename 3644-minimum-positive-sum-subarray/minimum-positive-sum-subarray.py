class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        min_sum = float('inf')
        n = len(nums)
        
        # Iterate over all possible starting points
        for i in range(n):
            current_sum = 0
            # Iterate over ending points to keep length between l and r
            for j in range(i, n):
                current_sum += nums[j]
                length = j - i + 1
                
                if length > r:
                    break
                
                if length >= l and current_sum > 0:
                    min_sum = min(min_sum, current_sum)
                    
        return min_sum if min_sum != float('inf') else -1