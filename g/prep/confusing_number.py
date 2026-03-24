"""A confusing number is a number that when rotated 180 degrees becomes a different number with each digit valid.

We can rotate digits of a number by 180 degrees to form new digits.

When 0, 1, 6, 8, and 9 are rotated 180 degrees, they become 0, 1, 9, 8, and 6 respectively.
When 2, 3, 4, 5, and 7 are rotated 180 degrees, they become invalid.
Note that after rotating a number, we can ignore leading zeros.

For example, after rotating 8000, we have 0008 which is considered as just 8.
Given an integer n, return true if it is a confusing number, or false otherwise."""

def confusingNumber(n: int) -> bool:
    rotation_map = {0: 0, 1: 1, 6: 9, 8: 8, 9: 6}
    
    original_n = n
    rotated_n = 0
    
    temp = n
    while temp > 0:
        digit = temp % 10
        
        if digit not in rotation_map:
            return False
        
        # Build rotated number from left to right
        rotated_n = rotated_n * 10 + rotation_map[digit]
        temp //= 10
        
    # Return true only if the rotated version is different from the original
    print(rotated_n)
    return rotated_n != original_n

print(confusingNumber(89))