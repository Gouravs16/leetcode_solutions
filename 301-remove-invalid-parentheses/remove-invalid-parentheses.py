from collections import deque

class Solution:
    def removeInvalidParentheses(self, s: str):
        
        def is_valid(string):
            balance = 0
            
            for ch in string:
                if ch == '(':
                    balance += 1
                elif ch == ')':
                    balance -= 1
                    
                    if balance < 0:
                        return False
            
            return balance == 0

        queue = deque([s])
        visited = {s}
        result = []
        found = False

        while queue:
            current = queue.popleft()

            # If valid, this is the minimum-removal level
            if is_valid(current):
                result.append(current)
                found = True

            # Once valid strings are found, don't remove more
            # parentheses from the next level.
            if found:
                continue

            # Generate strings by removing one character
            for i in range(len(current)):
                # Only parentheses need to be removed
                if current[i] not in "()":
                    continue

                new_string = current[:i] + current[i + 1:]

                if new_string not in visited:
                    visited.add(new_string)
                    queue.append(new_string)

        return result