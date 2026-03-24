"""Implement the myAtoi(string s) function, which converts a string to a 32-bit signed integer.

The algorithm for myAtoi(string s) is as follows:

    Whitespace: Ignore any leading whitespace (" ").
    Signedness: Determine the sign by checking if the next character is '-' or '+', assuming positivity if neither present.
    Conversion: Read the integer by skipping leading zeros until a non-digit character is encountered or the end of the string is reached. If no digits were read, then the result is 0.
    Rounding: If the integer is out of the 32-bit signed integer range [-231, 231 - 1], then round the integer to remain in the range. Specifically, integers less than -231 should be rounded to -231, and integers greater than 231 - 1 should be rounded to 231 - 1.

Return the integer as the final result."""

def myAtoi(s):
    INT_MIN, INT_MAX = -2**31, 2**31 - 1
    
    i, n = 0, len(s)
    
    while i < n and s[i] == ' ':
        i += 1
    
    if i == n:
        return 0
    
    # Sign detection
    sign = 1
    if s[i] in ['+', '-']:
        sign = -1 if s[i] == '-' else 1
        i += 1
    
    num = 0
    while i < n and s[i].isdigit():
        digit = ord(s[i]) - ord('0')
        
        # Clamp early if overflow is about to happen
        if num > (INT_MAX - digit) // 10:
            return INT_MAX if sign == 1 else INT_MIN
        
        num = num * 10 + digit
        i += 1
        
    return sign * num


print(myAtoi("   -42"))
print(myAtoi("4193 with words"))
print(myAtoi("91283472332"))
print(myAtoi("words and 987"))
