class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        result = []
        depth = 0
        
        for char in s:
            if char == '(':
                # If depth is greater than 0, it's not the outermost '('
                if depth > 0:
                    result.append(char)
                depth += 1
            else:
                # Decrement first to check if it's the outermost ')'
                depth -= 1
                # If depth is still greater than 0, it's not the outermost ')'
                if depth > 0:
                    result.append(char)
                    
        return "".join(result)
        