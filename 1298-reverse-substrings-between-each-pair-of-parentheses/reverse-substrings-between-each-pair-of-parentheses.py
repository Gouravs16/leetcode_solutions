class Solution:
    def reverseParentheses(self, s: str) -> str:
        n = len(s)
        paired = [0] * n
        stack = []
        
        # Step 1: Pair up the matching parentheses
        for i, char in enumerate(s):
            if char == '(':
                stack.append(i)
            elif char == ')':
                j = stack.pop()
                paired[i] = j
                paired[j] = i
                
        # Step 2: Traverse and build the result
        res = []
        i = 0
        direction = 1
        
        while i < n:
            if s[i] == '(' or s[i] == ')':
                # Teleport to the matching bracket and reverse direction
                i = paired[i]
                direction = -direction
            else:
                res.append(s[i])
            i += direction
            
        return "".join(res)