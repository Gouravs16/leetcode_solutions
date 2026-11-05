import bisect

class Solution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
        arr2.sort()
        count = 0
        
        for val in arr1:
            # Find insertion point for (val - d) in arr2
            idx = bisect.bisect_left(arr2, val - d)
            
            # If the element at idx exists and is <= val + d, then it falls in range [val - d, val + d]
            if idx < len(arr2) and arr2[idx] <= val + d:
                continue
                
            count += 1
            
        return count