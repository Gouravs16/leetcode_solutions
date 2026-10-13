class Solution:
    def maxAlternatingSum(self, nums: list[int]) -> int:
        # Square all elements and sort them in descending order
        squares = sorted([x * x for x in nums], reverse=True)
        
        # Calculate the number of positive positions
        n = len(squares)
        pos_count = (n + 1) // 2
        
        # Sum the largest squares and subtract the smallest ones
        return sum(squares[:pos_count]) - sum(squares[pos_count:])