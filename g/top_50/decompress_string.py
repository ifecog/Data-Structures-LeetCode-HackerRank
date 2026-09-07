"""Given a compressed string of format number[string], decompress it by repeating each string exactly number times. Nesting is allowed. Numbers can have multiple digits.
Example: 3[abc]4[ab]c → abcabcabcababababc
Example: 2[3[a]b] → aaabaaab"""

def decompress(s: str) -> str:
    stack = [] # (string_so_far, repeat_count)
    current_str = ""
    current_num = 0
    
    for ch in s:
        if ch.isdigit():
            current_num = current_num * 10 + int(ch)
        
        elif ch == "[":
            # Push current state, refresh for inner content
            stack.append((current_str, current_num))
            current_str = ""
            current_num = 0
        
        elif ch == "]":
            # Pop and repeat
            prev_str, repeat_count = stack.pop()
            current_str = prev_str + current_str * repeat_count
        
        else:
            # Regular letter
            current_str += ch
    
    return current_str


s = "3[abc]4[ab]c"
print(decompress(s))