class Solution:
    def minSwaps(self, nums: list[int]) -> int:
        # Helper function to calculate the sum of digits
        def get_digit_sum(n: int) -> int:
            total = 0
            while n > 0:
                total += n % 10
                n //= 10
            return total

        n = len(nums)
        
        # Store elements as a tuple: (digit_sum, original_value, original_index)
        arr = [(get_digit_sum(nums[i]), nums[i], i) for i in range(n)]
        
        # Sort based on digit sum (primary) and original value (secondary tiebreaker)
        arr.sort(key=lambda x: (x[0], x[1]))
        
        # visited array to keep track of elements already placed in correct cycles
        visited = [False] * n
        min_swaps = 0
        
        for i in range(n):
            # If the element is already visited or it is already in the correct position
            if visited[i] or arr[i][2] == i:
                continue
                
            # If it's not in the correct position, find the cycle it belongs to
            cycle_size = 0
            j = i
            
            while not visited[j]:
                visited[j] = True
                # Move to the index where the current element should actually be
                j = arr[j][2] 
                cycle_size += 1
                
            # A cycle of 'k' elements requires 'k - 1' swaps to be resolved
            if cycle_size > 1:
                min_swaps += (cycle_size - 1)
                
        return min_swaps