"""Given a signed 32-bit integer x, return x with its digits reversed. If reversing x causes the value to go outside the signed 32-bit integer range [-231, 231 - 1], then return 0.

Assume the environment does not allow you to store 64-bit integers (signed or unsigned)."""

def reverse(x: int) -> int:
    INT_MIN, INT_MAX = -2**31, 2**31 - 1
    
    sign = 1 if x > 0 else -1
    x = abs(x)
    res = 0
    
    while x > 0:
        digit = x % 10
        x //= 10
        
        # Check for overflow before multiplying by 10
        if res > INT_MAX // 10:
            return 0
        if res == INT_MAX // 10 and digit > INT_MAX % 10:
            return 0
        
        res = res * 10 + digit
    
    return sign * res

print(reverse(123))