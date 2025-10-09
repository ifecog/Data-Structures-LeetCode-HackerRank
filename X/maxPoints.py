"""Given an array of points where points[i] = [xi, yi] represents a point on the X-Y plane, return the maximum number of points that lie on the same straight line."""
import math
from collections import defaultdict


def maxPoints(points):
    n = len(points)
    
    # Base case: 0, 1, 2 points
    if n <= 2:
        return n
    
    max_points = 0
    
    for i in range(n):
        slopes = defaultdict(int) # To count points with the same slope relative to points[i]
        duplicates = 1 # Count the current point itself
        x1, y1 = points[i] # Coordinates of the current point
        
        for j in range(n):
            if i == j:
                continue # Skip comparing the point to itself
            x2, y2 = points[j] # Coordinates of the other point
            
            if x1 == x2 and y1 == y2:
                duplicates += 1 # Count duplicate points
                continue
            
            # Calculate the differences in x and y
            dx, dy = x2 - x1, y2 - y1

            # Compute the greatest common divisor (GCD) to reduce the slope to simplest form
            gcd_val = math.gcd(dx, dy)
            slope = (dx // gcd_val, dy // gcd_val)
            
            # Increment the count for this slope
            slopes[slope] += 1
        
        # Determine the maximum number of points on any line through points[i]
        if slopes:
            current_max = max(slopes.values()) + duplicates
        else:
            current_max = duplicates
            
        max_points = max(max_points, current_max)
    
    return max_points    


points = [[1,1],[2,2],[3,3]]
print(maxPoints(points))