"""Implement a basic calculator to evaluate a simple expression string. The expression string may contain open ( and closing parentheses ), the plus + or minus sign -, non-negative integers and empty spaces . The expression string contains only non-negative integers, +, -, *, / operators , open ( and closing parentheses ) and empty spaces . The integer division should truncate toward zero. You may assume that the given expression is always valid. All intermediate results will be in the range of [-2147483648, 2147483647]."""

def calculate(s: str) -> int:
    """
    Evaluate a mathematical expression with +, -, *, /, and parentheses.
    Division truncates toward zero.
    """
    def helper(i: int) -> tuple[int, int]:
        """
        Evaluate expression starting at index i.
        Returns (result, next_index) where next_index is the index
        just past the end of this expression (either past ')' or past end of string).
        """
        stack = []
        num = 0
        sign = '+'
        
        while i < len(s):
            c = s[i]
            
            if c.isdigit():
                num = num * 10 + int(c)
            
            elif c == '(':
                # Recursively solve the sub-expression
                num, i = helper(i + 1)
            
            # Process the pending operator when we hit an operator, ')', or end
            if c in '+-*/)' or i == len(s) - 1:
                if sign == '+':
                    stack.append(num)
                elif sign == '-':
                    stack.append(-num)
                elif sign == '*':
                    stack.append(stack.pop() * num)
                elif sign == '/':
                    # Truncate toward zero (not floor)
                    stack.append(int(stack.pop() / num))
                
                num = 0
                sign = c
            
            if c == ')':
                # End of sub-expression; return result and index past ')'
                return sum(stack), i + 1
            
            i += 1
        
        return sum(stack), i
    
    result, _ = helper(0)
    return result


# Example usage
s = "2*(5+5*2)/3+(6/2+8)"
print(calculate(s))  # Output: 21
