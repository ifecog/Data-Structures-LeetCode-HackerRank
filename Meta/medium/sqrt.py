"""Given a non-negative integer x, return the square root of x rounded down to the nearest integer. The returned integer should be non-negative as well.

You must not use any built-in exponent function or operator.

For example, do not use pow(x, 0.5) in c++ or x ** 0.5 in python."""

def mySqrt(x):
    if x < 2:
        return x
    
    low, high = 1, x // 2
    ans = 1 # This holds the best possible result
    
    while low <= high:
        mid = (low + high) // 2
        
        if x == mid * mid:
            return mid
        
        elif x > mid * mid:
            ans = mid
            low = mid + 1
        else:
            high = mid - 1
            
    return ans

print(mySqrt(9))