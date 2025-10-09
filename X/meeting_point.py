"""A group of two or more people wants to meet and minimize the total travel distance. You are given a 2D grid of values 0 or 1, where each 1 marks the home of someone in the group. The distance is calculated using Manhattan Distance, where distance(p1, p2) = |p2.x - p1.x| + |p2.y - p1.y|."""

def minTotalDistance(grid):
    m, n = len(grid), len(grid[0])
    rows = []
    cols = []
    
    # Helper funtion to compute total distance to the median
    def minDist(points):
        points.sort()
        
        i, j = 0, len(points) - 1
        dist = 0
        
        while i < j:
            dist += points[j] - points[i]
            i += 1
            j -= 1
        
        return dist
    
    # Collect al x-coordinate (rows) where grid[i][j] == 1
    for i in range(m):
        for j in range(n):
            if grid[i][j] == 1:
                rows.append(i)
                
    # Collect all y-coordinate (cols) where grid[i][j] == 1
    for j in range(n):
        for i in range(m):
            if grid[i][j] == 1:
                cols.append(j)
                
    return minDist(rows) + minDist(cols)

# Example usage
grid = [
    [1, 0, 0, 0, 1],
    [0, 0, 0, 0, 0],
    [0, 0, 1, 0, 0]
]

print(minTotalDistance(grid))  # Output: 6
