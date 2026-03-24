"""Given an array of points where points[i] = [xi, yi] represents a point on the X-Y plane, return the maximum number of points that lie on the same straight line."""

import math
from collections import defaultdict


def maxPoints(points):
    n = len(points)
    if n <= 2:
        return n
    
    max_points = 1
    
    for i in range(n):
        slopes = defaultdict(int)
        x1, y1 = points[i]
        
        for j in range(i + 1, n):
            x2, y2 = points[j]
            dx, dy = x2 - x1, y2 - y1
            
            # Simplify slope representation
            if dx == 0:
                slope = float('inf')  # Vertical line
            else:
                slope = dy / dx  # Use float for simplicity
            
            slopes[slope] += 1
        
        if slopes:
            curr_max = max(slopes.values()) + 1  # +1 for points[i] itself
            max_points = max(max_points, curr_max)
        else:
            max_points = max(max_points, 1)  # At least the point itself
    
    return max_points


# Example usage
points = [[1,1],[2,2],[3,3]]
print(maxPoints(points))