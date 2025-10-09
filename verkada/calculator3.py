"""Implement a basic calculator to evaluate a simple expression string. The expression string may contain open ( and closing parentheses ), the plus + or minus sign -, non-negative integers and empty spaces . The expression string contains only non-negative integers, +, -, *, / operators , open ( and closing parentheses ) and empty spaces . The integer division should truncate toward zero. You may assume that the given expression is always valid. All intermediate results will be in the range of [-2147483648, 2147483647]."""

def calculate(s):
    def helper(it):
        stack = []
        num = 0
        sign = '+'
        
        while it[0] < len(s):
            c = s[it[0]]
            
            if c.isdigit():
                num = num * 10 + int(c)
                
            if c == '(':
                it[0] += 1 # move past '('
                num = helper(it) # recursively solve inside
            
            if c != ' ' or it[0] == len(s) - 1:
                if sign == '+':
                    stack.append(num)
                elif sign == '-':
                    stack.append(-num)
                elif sign == '*':
                    stack.append(stack.pop() * num)
                elif sign == '/':
                    prev = stack.pop()
                    stack.append(int(prev / num))
                
                num = 0
                sign = c
                
            if c == ')':
                break
            
            it[0] += 1
        
        return sum(stack)
    
    return helper([0])


s = "2*(5+5*2)/3+(6/2+8)"
print(calculate(s))