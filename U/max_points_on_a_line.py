"""Given an array of points where points[i] = [xi, yi] represents a point on the X-Y plane, return the maximum number of points that lie on the same straight line."""

import math
from collections import defaultdict


def maxPoints(points):
    n = len(points)
    # Edge case
    if n <= 2:
        return n
    
    max_points = 0
    
    for i in range(n):
        slopes = defaultdict(int) # to count points with the same slope relative to points[i]
        duplicates = 1
        x1, y1 = points[i]
        
        for j in range(n):
            if i == j:
                continue
            
            x2, y2 = points[j]            
            if x1 == x2 and y1 == y2:
                duplicates += 1
                continue
            
            dx, dy = x2 - x1, y2 - y1
            
            # Calculate the GCD to reduce the slope to the simplest form
            gcd_val = math.gcd(dx, dy)
            slope = (dx // gcd_val, dy // gcd_val)
            
            # Increment the count for this slope
            slopes[slope] += 1
            
        # Determine the max number of points on any line through points[i]
        if slopes:
            current_max = max(slopes.values()) + duplicates
        else:
            current_max = duplicates
        
        max_points = max(max_points, current_max)
    
    return max_points


# Example usage
points = [[1,1],[2,2],[3,3]]
print(maxPoints(points))