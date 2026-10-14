class Solution:
    def maxSumOfSquares(self, num: int, sum: int) -> str:
        # If the required sum is greater than the max possible sum with 'num' digits
        if sum > num * 9:
            return ""
        
        # Calculate the number of 9s, the remainder, and the number of 0s
        nines = sum // 9
        remainder = sum % 9
        zeros = num - nines - (1 if remainder > 0 else 0)
        
        # Build the result string
        res = []
        if nines > 0:
            res.append("9" * nines)
        if remainder > 0:
            res.append(str(remainder))
        if zeros > 0:
            res.append("0" * zeros)
            
        return "".join(res)