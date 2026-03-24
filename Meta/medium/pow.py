"""Implement pow(x, n), which calculates x raised to the power n (i.e., xn)."""

def pow(x, n):
    # Base case: x^0 = 1
    if n == 0:
        return 1.0
    
    # Handle negative exponent: x^(-n) = 1 / x^n
    if n < 0:
        x = 1/x  # Invert the base
        n = -n   # Use positive exponent
    
    # Exponentiation by Squaring (Binary Exponentiation)
    res = 1.0
    curr_product = x # Stores x^(2^i)
    
    # Loop while n > 0 (checking n's binary representation)
    while n > 0:
        # If the LSB of n is 1 (n is odd), this power of x is needed for the result
        if n % 2 == 1:
            res *= curr_product
        
        # Square the current product for the next power of 2 (x^2, x^4, x^8, ...)
        curr_product *= curr_product
        
        # Move to the next bit of n (n = n // 2)
        n //= 2
    
    return res