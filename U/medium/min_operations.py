"""You are given a positive integer n, you can do the following operation any number of times:

Add or subtract a power of 2 from n.
Return the minimum number of operations to make n equal to 0.

A number x is power of 2 if x == 2i where i >= 0."""

def minOperations(n):
    ops = 0
    
    while n != 0:
        # Find the largest power of 2 <= n
        p = 1
        while p * 2 <= n:
            p *= 2
            
        # Choose the better move
        if n - p <= (p * 2) - n:
            n -= p
        else:
            n = (p * 2) - n
            
        ops += 1
    
    return ops


print(minOperations(39))