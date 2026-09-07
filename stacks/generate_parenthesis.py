"""Given n pairs of parentheses, write a function to generate all combinations of well-formed parentheses."""

def generateParenthesis(n):
    result = []
    
    def backtrack(current, open_count, close_count):
        # Base Case: If the current string is complete
        if len(current) == 2 * n:
            result.append(current)
            return
        
        # Try adding an opening bracket if we still have one left
        if open_count < n:
            backtrack(current + '(', open_count + 1, close_count)
        
        # Try adding a closing bracket if we've opened more
        if close_count < open_count:
            backtrack(current + ')', open_count, close_count + 1)
            
    # Start the recursion
    backtrack('', 0, 0)
    return result

# Example usage
print(generateParenthesis(3)) 
    