"""There is a one-dimensional garden on the x-axis. The garden starts at the point 0 and ends at the point n. (i.e., the length of the garden is n).

There are n + 1 taps located at points [0, 1, ..., n] in the garden.

Given an integer n and an integer array ranges of length n + 1 where ranges[i] (0-indexed) means the i-th tap can water the area [i - ranges[i], i + ranges[i]] if it was open.

Return the minimum number of taps that should be open to water the whole garden, If the garden cannot be watered return -1."""

def minTaps(n, ranges):
    max_reach = [0] * (n + 1)
    
    # Build max_reach[i]: Furthest point we can go from point i
    for i in range(n + 1):
        left = max(0, i - ranges[i])
        right = min(n, i + ranges[i])
        
        # For each tap, update the max_reach at the left boundary.
        # It records: "starting from left, I can go as far as right."
        max_reach[left] = max(max_reach[left], right)
        
    i = 0
    farthest = 0  # Farthest we can reach in the current step
    end = 0     # Current end of covered range
    taps_opened = 0
    
    while i <= n:
        taps_opened += 1
        while i <= n and i <= end:
            farthest = max(farthest, max_reach[i])
            i += 1
            
        if farthest <= end:
            return -1 # Cannot proceed further
        
        end = farthest
        if end >= n:
            return taps_opened
        
    return -1
    

# Example usage
n = 5
ranges = [3,4,1,1,0,0]
print(minTaps(n, ranges))