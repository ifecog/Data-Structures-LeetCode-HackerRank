"""Given a positive integer n, find and return the longest distance between any two adjacent 1's in the binary representation of n. If there are no two adjacent 1's, return 0.

Two 1's are adjacent if there are only 0's separating them (possibly no 0's). The distance between two 1's is the absolute difference between their bit positions. For example, the two 1's in "1001" have a distance of 3."""

def binaryGap(n):
    last = -1 # Position of the last seen '1' bit
    max_dist = 0 # Longest distance between 2 1s
    pos = 0 # Current bit position
    
    while n > 0:
        if n & 1:
            if last != -1:
                max_dist = max(max_dist, pos - last)
            last = pos
            
        n >>= 1 # Right shift to move to the next bit
        pos += 1 # Move to next bit position
        
    return max_dist
  
    
# Example usage
n = 22
print(binaryGap(22))
    