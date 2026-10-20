class Solution:
    def sortableIntegers(self, nums: list[int]) -> int:
        n = len(nums)
        s_nums = sorted(nums)
        
        # KMP algorithm to find if 'pat' is a sublist of 'txt' in O(N) time
        def check_cyclic(pat, txt):
            m = len(pat)
            n_txt = len(txt)
            
            if m == 0:
                return True
                
            # Compute LPS (Longest Prefix Suffix) array
            lps = [0] * m
            length = 0
            i = 1
            while i < m:
                if pat[i] == pat[length]:
                    length += 1
                    lps[i] = length
                    i += 1
                else:
                    if length != 0:
                        length = lps[length - 1]
                    else:
                        lps[i] = 0
                        i += 1
            
            # Search for pat in txt
            i = 0
            j = 0
            while i < n_txt:
                if pat[j] == txt[i]:
                    j += 1
                    i += 1
                
                if j == m:
                    return True
                elif i < n_txt and pat[j] != txt[i]:
                    if j != 0:
                        j = lps[j - 1]
                    else:
                        i += 1
                        
            return False

        # 1. Find all possible divisors of n
        divisors = []
        for i in range(1, int(n**0.5) + 1):
            if n % i == 0:
                divisors.append(i)
                if i != n // i:
                    divisors.append(n // i)
        
        ans = 0
        
        # 2. Check each divisor
        for k in divisors:
            valid = True
            for i in range(0, n, k):
                B = nums[i : i+k]
                S = s_nums[i : i+k]
                
                # S must be a substring of B + B[:-1] to be a valid cyclic rotation
                if not check_cyclic(S, B + B[:-1]):
                    valid = False
                    break
                    
            if valid:
                ans += k
                
        return ans