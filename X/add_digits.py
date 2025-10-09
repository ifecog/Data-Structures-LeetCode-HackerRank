"""Given an integer num, repeatedly add all its digits until the result has only one digit, and return it."""

def addDigits(num):
    # Continue the loop until the number becomes a single digit
    while num >= 10:
        sum_digits = 0
        while num > 0:
            last_digit = num % 10
            sum_digits += last_digit
            num //= 10
        
        num = sum_digits
    
    return num