class Solution:
    def reverseParentheses(self, s: str) -> str:
        n = len(s)
        stack = []
        pair = [0] * n
        
        # Step 1: Precompute the matching pairs of parentheses
        for i in range(n):
            if s[i] == '(':
                stack.append(i)
            elif s[i] == ')':
                j = stack.pop()
                pair[i] = j
                pair[j] = i
                
        # Step 2: Traverse the string using the "wormhole" technique
        res = []
        i = 0
        direction = 1
        
        while i < n:
            if s[i] == '(' or s[i] == ')':
                # Teleport to the matching parenthesis and reverse direction
                i = pair[i]
                direction = -direction
            else:
                # Add the character to our result
                res.append(s[i])
            
            # Move to the next index in the current direction
            i += direction
            
        return "".join(res)