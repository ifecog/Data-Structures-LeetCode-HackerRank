"""Implement pow(x, n), which calculates x raised to the power n (i.e., xn)."""

def myPos(x, n):
    if n == 0:
        return 1.0
    
    if n < 0:
        x = 1/x
        n = -n
        
    result = 1.0
    current_product = x
    
    while n > 0:
        if n % 2 == 1:
            result *= current_product
        
        current_product *= current_product
        
        n //= 2
        
    return result
