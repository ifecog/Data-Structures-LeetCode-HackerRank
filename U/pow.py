"""Implement pow(x, n), which calculates x raised to the power n (i.e., xn)."""

def myPow(x, n):
    # Edge cases
    if n == 0:
        return 1.0
    
    if n == 1:
        return x
    
    # Handle negative exponent
    if n < 0:
        x = 1/x
        n = -n
        
    result = 1.0 # Stores the final result
    current_product = x # The base that will be squared at eaach step
    
    while n > 0:
        if n % 2 == 1:
            result *= current_product
        
        current_product *= current_product
        
        n //= 2
        
    return result
