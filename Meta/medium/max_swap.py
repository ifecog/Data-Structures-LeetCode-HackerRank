"""You are given an integer num. You can swap two digits at most once to get the maximum valued number.

Return the maximum valued number you can get."""

def maximumSwap(num):
    digits = list(str(num))
    
    # Record the last index of each digit
    last = {int(d): i for i, d in enumerate(digits)}
    
    for i, ch in enumerate(digits):
        curr = int(ch)
        
        # Look for a larger digit
        for d in range(9, curr, -1):
            if d in last and last[d] > i:
                # swap
                j = last[d]
                digits[i], digits[j] = digits[j], digits[i]
                return int(''.join(digits))
    
    return num


print(maximumSwap(2736))   # 7236
print(maximumSwap(9973))   # 9973