"""Given a string num which represents an integer, return true if num is a strobogrammatic number.

A strobogrammatic number is a number that looks the same when rotated 180 degrees (looked at upside down)."""

def isStrobogrammatic(num: str) -> bool:
    rotation_map = {'0': '0', '1': '1', '6': '9', '8': '8', '9': '6'}
    left, right = 0, len(num) - 1
    
    while left <= right:
        left_digit = num[left]
        right_digit = num[right]
        
        if left_digit not in rotation_map and rotation_map[left_digit] != right_digit:
            return False
        
        left += 1
        right -= 1
    
    return True

n = "69"
print(isStrobogrammatic(n))