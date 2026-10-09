class Solution:
    def minInsertions(self, s: str) -> int:
        insertions = 0
        right_needed = 0
        
        for char in s:
            if char == '(':
                # If we need an odd number of right parentheses, we have a single ')' 
                # missing its partner to make a '))' pair. Insert one ')' here.
                if right_needed % 2 != 0:
                    insertions += 1
                    right_needed -= 1
                
                # Each '(' requires two ')'
                right_needed += 2
                
            else: # char == ')'
                right_needed -= 1
                
                # If right_needed becomes negative, it means we found a ')' 
                # but don't have a matching '(' before it.
                if right_needed < 0:
                    insertions += 1      # Insert a '('
                    right_needed += 2    # We now need one more ')' to complete the pair
                    
        # Add any unmatched open parentheses that still need closing brackets
        return insertions + right_needed