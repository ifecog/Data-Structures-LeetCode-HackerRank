"""Given two strings s and t, return true if they are equal when both are typed into empty text editors. '#' means a backspace character.

Note that after backspacing an empty text, the text will continue empty."""

def backspaceCompare(s: str, t: str) -> bool:
    if not s and not t:
        return True
      
    stack1, stack2 = [], []
        
    for ch in s:
        if ch == '#':
            stack1.pop() if stack1 else []
        else:
            stack1.append(ch)           
        
    for ch in t:
        if ch == '#':
            stack2.pop() if stack2 else []
        else:
            stack2.append(ch)           
        
    print(stack1)
    print(stack2)
        
    return ''.join(stack1) == ''.join(stack2)


def backspaceCompare2(s: str, t: str) -> bool:
    i, j = len(s) - 1, len(t) - 1
    skip_s, skip_t = 0, 0
    
    while i >= 0 or j >= 0:
        # Process s from the end
        while i >= 0:
            if s[i] == '#':
                skip_s += 1
                i -= 1
            elif skip_s > 0:
                skip_s -= 1
                i -= 1
            else:
                break
        
        # Process t from the end
        while j >= 0:
            if t[j] == '#':
                skip_t += 1
                j -= 1
            elif skip_t > 0:
                skip_t -= 1
                j -= 1
            else:
                break
        
        # Compare current characters
        if i >= 0 and j >= 0:
            if s[i] != t[j]:
                return False
        elif i >= 0 or j >= 0:
            # One string has characters left, the other doesn't
            return False
        
        i -= 1
        j -= 1
    
    return True


s = "ab#c"
t = "ad#c"
print(backspaceCompare(s, t))
s = "a"
t = "aa#a"
print(backspaceCompare2(s, t))