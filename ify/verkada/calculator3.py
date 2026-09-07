"""Implement a basic calculator to evaluate a simple expression string. The expression string may contain open ( and closing parentheses ), the plus + or minus sign -, non-negative integers and empty spaces . The expression string contains only non-negative integers, +, -, *, / operators , open ( and closing parentheses ) and empty spaces . The integer division should truncate toward zero. You may assume that the given expression is always valid. All intermediate results will be in the range of [-2147483648, 2147483647]."""

def calculate(s):
    def helper(it):
        """
        Recursive helper function that evaluates an expression 
        starting at the current position `it[0]`.
        
        - Uses a stack to handle numbers and operator precedence.
        - Recursively solves sub-expressions inside parentheses.
        - Returns the evaluated result of the current expression.
        """
        stack = []
        num = 0
        sign = '+'  # last seen operator
        
        while it[0] < len(s):
            c = s[it[0]]
            
            if c.isdigit():
                # Build the current number (may have multiple digits)
                num = num * 10 + int(c)
                
            if c == '(':
                # Enter sub-expression, solve it recursively
                it[0] += 1  # move past '('
                num = helper(it)
            
            # If current char is an operator, closing parenthesis, or end of string
            if c in '+-*/)' or it[0] == len(s) - 1:
                # Process the previous operator with the current number
                if sign == '+':
                    stack.append(num)
                elif sign == '-':
                    stack.append(-num)
                elif sign == '*':
                    stack.append(stack.pop() * num)
                elif sign == '/':
                    prev = stack.pop()
                    # Truncate toward zero
                    stack.append(int(prev / num))
                
                # Reset for next number
                num = 0
                sign = c  # update sign to current operator
            
            if c == ')':
                # End of current sub-expression, return its result
                break
            
            it[0] += 1
        
        return sum(stack)  # Final result of this expression
    
    return helper([0])


# Example usage
s = "2*(5+5*2)/3+(6/2+8)"
print(calculate(s))  # Output: 21
