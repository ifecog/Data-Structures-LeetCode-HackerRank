"""Given a string containing just the characters '(' and ')', find the length of the longest valid (well-formed) parenthesis substring.
"""

def longestValidParentheses(s):
    # Initialize a stack with -1 to handle the base case for valid substrings starting at index 0
    stack = [-1]
    max_length = 0  # Variable to keep track of the maximum valid parentheses length found

    # Iterate through each character in the string along with its index
    for i, ch in enumerate(s):
        if ch == '(':
            # Push the index of '(' onto the stack
            stack.append(i)
        else:
            # Pop the top element from the stack for ')'
            stack.pop()
            if not stack:
                # If stack is empty, push the current index as a new base
                stack.append(i)
            else:
                # Calculate the length of the current valid substring
                current_length = i - stack[-1]
                # Update max_length if the current valid substring is longer
                max_length = max(max_length, current_length)

    # Return the maximum valid parentheses length found
    return max_length  
    
    
# Example usage:
s = "(()())"
print(longestValidParentheses(s)) 
