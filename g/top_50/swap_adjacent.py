"""In a string composed of 'L', 'R', and 'X' characters, like "RXXLRXRXL", a move consists of either replacing one occurrence of "XL" with "LX", or replacing one occurrence of "RX" with "XR". Given the starting string start and the ending string result, return True if and only if there exists a sequence of moves to transform start to result.
"""

def canTransform(start, result):   
    # Check if the strings contain the same characters
    if start.replace('X', '') != result.replace('X', ''):
        return False
    
    n = len(start)
    j = 0
    
    # Compare L and R positions
    for i, char in enumerate(start):
        if char == 'X':
            continue
        
        # Move the result's pointer to match a non-X character
        while j < n and result[j] == 'X':
            j += 1
        
        if j >= n or char != result[j]:
            return False
        
        if char == 'L' and i < j:
            return False
        if char == 'R' and i > j:
            return False
        j += 1
        
    return True

# Example usage
north = "RXXLRXRXL"
south = "XRLXXRRLX"
print(canTransform(north, south))
