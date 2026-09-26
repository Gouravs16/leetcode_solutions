class Solution:
    def evaluate(self, s: str, knowledge: list[list[str]]) -> str:
        # Convert knowledge to a dictionary for O(1) average time complexity lookups
        knowledge_dict = {k: v for k, v in knowledge}
        
        res = []
        current_key = []
        in_bracket = False
        
        for char in s:
            if char == '(':
                in_bracket = True
            elif char == ')':
                # Bracket is closed, evaluate the key we've collected
                key_str = "".join(current_key)
                # Append the mapped value, or "?" if not found
                res.append(knowledge_dict.get(key_str, "?"))
                
                # Reset the key collector and state
                current_key = []
                in_bracket = False
            else:
                if in_bracket:
                    current_key.append(char)
                else:
                    res.append(char)
                    
        # Join the list into a single string for the final output
        return "".join(res)