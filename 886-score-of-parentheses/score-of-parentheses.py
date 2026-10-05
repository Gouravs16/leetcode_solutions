class Solution:
    def scoreOfParentheses(self, s: str) -> int:
        score = 0
        depth = 0
        
        for i in range(len(s)):
            if s[i] == '(':
                depth += 1
            else:
                depth -= 1
                # If we find a core "()", add 2^depth to the score
                if s[i-1] == '(':
                    score += 1 << depth  # 1 << depth is equivalent to 2^depth
                    
        return score