"""Given a string s containing only three types of characters: '(', ')' and '*', return true if s is valid.

The following rules define a valid string:

Any left parenthesis '(' must have a corresponding right parenthesis ')'.
Any right parenthesis ')' must have a corresponding left parenthesis '('.
Left parenthesis '(' must go before the corresponding right parenthesis ')'.
'*' could be treated as a single right parenthesis ')' or a single left parenthesis '(' or an empty string ""."""

def checkValidString(s):
    min_open = 0  # minimum possible '(' count
    max_open = 0  # maximum possible '(' count
    
    for ch in s:
        if ch == '(':
            min_open += 1
            max_open += 1
        elif ch == ')':
            min_open -= 1
            max_open -= 1
        else: # for '*'
            min_open -= 1
            max_open += 1
        
        if min_open < 0:
            min_open = 0
        
        if max_open < 0:
            return False
    
    # if we've closed all opens, it is valid
    return min_open == 0


s = "(*))"
print(checkValidString(s))