"""Given two integers representing the numerator and denominator of a fraction, return the fraction in string format.

If the fractional part is repeating, enclose the repeating part in parentheses

If multiple answers are possible, return any of them.

It is guaranteed that the length of the answer string is less than 104 for all the given inputs.

Note that if the fraction can be represented as a finite length string, you must return it."""

def fractionToDecimal(numerator: int, denominator: int) -> str:
    # Handle zero numerator
    if numerator == 0:
        return 0
    
    res = []
    
    # Handle sign
    if (numerator < 0) ^ (denominator < 0):
        res.append('-')
        
    numerator = abs(numerator)
    denominator = abs(denominator)
    
    integer_part = numerator // denominator
    res.append(str(integer_part))
    
    remainder = numerator % denominator
    if remainder == 0:
        return ''.join(res)
    
    res.append('.')
    
    seen = {} # remainder -> position in res
    
    while remainder != 0:
        if remainder in seen:
            # Insert parenthesis around repeating part
            idx = seen[remainder]
            res.insert(idx, '(')
            res.append(')')
            break
        
        seen[remainder] = len(res)
        remainder *= 10
        res.append(str(remainder // denominator))
        remainder %= denominator
        
    return ''.join(res)

print(fractionToDecimal(1, 2))