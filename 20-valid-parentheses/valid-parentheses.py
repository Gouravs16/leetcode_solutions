class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        # Mapping of closing brackets to their corresponding opening brackets
        mapping = {")": "(", "}": "{", "]": "["}
        
        for char in s:
            if char in mapping:
                # Pop the top element if stack is not empty, else assign a dummy value
                top_element = stack.pop() if stack else '#'
                
                # If the mapped opening bracket doesn't match the stack's top
                if mapping[char] != top_element:
                    return False
            else:
                # It is an opening bracket, push it onto the stack
                stack.append(char)
                
        # Return True if stack is empty, meaning all brackets matched
        return not stack