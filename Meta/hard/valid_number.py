"""Given a string s, return whether s is a valid number.

For example, all the following are valid numbers: "2", "0089", "-0.1", "+3.14", "4.", "-.9", "2e10", "-90E3", "3e+7", "+6e-1", "53.5e93", "-123.456e789", while the following are not valid numbers: "abc", "1a", "1e", "e3", "99e2.5", "--6", "-+3", "95a54e53".

Formally, a valid number is defined using one of the following definitions:

    An integer number followed by an optional exponent.
    A decimal number followed by an optional exponent.

An integer number is defined with an optional sign '-' or '+' followed by digits.

A decimal number is defined with an optional sign '-' or '+' followed by one of the following definitions:

    Digits followed by a dot '.'.
    Digits followed by a dot '.' followed by digits.
    A dot '.' followed by digits.

An exponent is defined with an exponent notation 'e' or 'E' followed by an integer number.

The digits are defined as one or more digits."""

def isNumber(s):
    seen_digit = False
    seen_dot = False
    seen_exp = False
    digit_after_exp = True # becomes false once we see 'e'
    
    signs = ['+', '-']
    exponents = ['e', 'E']
    
    for i, ch in enumerate(s):
        if ch.isdigit():
            seen_digit = True
            if seen_exp:
                digit_after_exp = True
        
        elif ch in signs:
            # Sign is allowed only at start or right after exponent
            if i > 0 and s[i-1] not in exponents:
                return False
        
        elif ch in exponents:
            # Exponent requires digit before it and can only appear once
            if seen_exp or not seen_digit:
                return False
            seen_exp = True
            digit_after_exp = False
            
        elif ch == '.':
            # Dot cannot appear twice or appear after exponent
            if seen_dot or seen_exp:
                return False
            seen_dot = True
    
        else:
            return False # invalid character
        
    return seen_digit and digit_after_exp
    
print(isNumber("2"))            # True
print(isNumber("0089"))         # True
print(isNumber("-0.1"))         # True
print(isNumber("2e10"))         # True
print(isNumber("1e"))           # False
print(isNumber("e3"))           # False
print(isNumber("99e2.5"))       # False
print(isNumber("--6"))          # False
print(isNumber("95a54e53"))     # False