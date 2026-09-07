"""Given a string s of '(' , ')' and lowercase English characters.

Your task is to remove the minimum number of parentheses ( '(' or ')', in any positions ) so that the resulting parentheses string is valid and return any valid string.

Formally, a parentheses string is valid if and only if:

It is the empty string, contains only lowercase characters, or
It can be written as AB (A concatenated with B), where A and B are valid strings, or
It can be written as (A), where A is a valid string."""
def minRemoveToMakeValid(s):
    s = list(s)
    stack = []
    
    for i, ch in enumerate(s):
        if ch == '(':
            stack.append(i)
        elif ch == ')':
            if stack:
                stack.pop()
            else:
                s[i] = ''
    
    for i in stack:
        s[i] = ''
        
    return ''.join(s)

s = "lee(t(c)o)de)"
print(minRemoveToMakeValid(s))


# def minRemoveToMakeValid(s):
#     indexes_to_remove = set()
#     stack = []
    
#     for i, ch in enumerate(s):
#         if ch == '(':
#             stack.append(i)
#         elif ch == ')':
#             stack.pop() if stack else indexes_to_remove.add(i)
            
#     # Add remaining umpatched '(' to removal set
#     indexes_to_remove.update(stack)
    
#     # Build result string
#     res = []
#     for i, ch in enumerate(s):
#         if i not in indexes_to_remove:
#             res.append(ch)
    
#     return ''.join(res)

# s = "lee(t(c)o)de)"
# print(minRemoveToMakeValid(s))