class Solution:
    def minOperations(self, s: str) -> int:
        # 1. Check if the string is already sorted
        if all(s[i] <= s[i+1] for i in range(len(s) - 1)):
            return 0
            
        n = len(s)
        
        # 2. If length is 2 and not sorted, it's impossible
        if n == 2:
            return -1
            
        mn = min(s)
        mx = max(s)
        
        # 3. Can we solve it in 1 operation?
        if s[0] == mn or s[-1] == mx:
            return 1
            
        # 4. Worst-case scenario requiring 3 operations
        if s[0] == mx and s.count(mx) == 1 and s[-1] == mn and s.count(mn) == 1:
            return 3
            
        # 5. Fallback for all other solvable combinations
        return 2