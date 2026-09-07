def calculate1(s: str):
    stack = []
    current_num = 0
    result = 0
    sign = 1
    
    for ch in s:
        if ch.isdigit():
            current_num = current_num * 10 + int(ch)
        
        elif ch == '+':
            result += current_num * sign
            current_num = 0
            sign = 1
        elif ch == '-':
            result += current_num * sign
            current_num = 0
            sign = -1
        elif ch == '(':
            stack.append(result)
            stack.append(sign)
            result = 0
            sign = 1
        elif ch == ')':
            result += current_num * sign
            current_num = 0
            result *= stack.pop()
            result += stack.pop()
            
    result += current_num * sign
    return result


def calculate(s: str):
    s = s.replace(' ', '')
    stack = []
    num = 0
    sign = '+'
    
    for i, ch in enumerate(s):
        if ch.isdigit():
            num = num * 10 + int(ch)
        
        if ch in '+-*/' or i == len(s) - 1:
            if sign == '+':
                stack.append(num)
            elif sign == '-':
                stack.append(-num)
            elif sign == '*':
                stack.append(stack.pop() * num)
            elif sign == '/':
                # prev = stack.pop()
                stack.append(stack.pop() / num)
            
            num = 0
            sign = ch
    
    return sum(stack)


s = "3+2*2"
print(calculate(s))