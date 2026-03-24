"""You are given an array of points in the X-Y plane points where points[i] = [xi, yi].

Return the minimum area of a rectangle formed from these points, with sides parallel to the X and Y axes. If there is not any such rectangle, return 0."""

def minAreaRect(points):
    n = len(points)
    point_set = set(map(tuple, points))
    min_area = float('inf')
    
    for i in range(n):
        x1, y1 = points[i]
        for j in range(i + 1, n):
            x2, y2 = points[j]
            
            if x1 == x2 or y1 == y2:
                continue
            
            # Check if other rectangle corner exists
            if (x1, y2) in point_set and (x2, y1) in point_set:
                area = abs(x1 - x2) * abs(y1 - y2)
                min_area = min(min_area, area)
    
    return 0 if min_area == float('inf') else min_area