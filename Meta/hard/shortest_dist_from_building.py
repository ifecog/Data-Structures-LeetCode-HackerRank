"""
You are given an m x n grid grid of values 0, 1, or 2, where:

    each 0 marks an empty land that you can pass by freely,
    each 1 marks a building that you cannot pass through, and
    each 2 marks an obstacle that you cannot pass through.

You want to build a house on an empty land that reaches all buildings in the shortest total travel distance. You can only move up, down, left, and right.

Return the shortest travel distance for such a house. If it is not possible to build such a house according to the above rules, return -1.

The total travel distance is the sum of the distances between the houses of the friends and the meeting point.

The distance is calculated using Manhattan Distance, where distance(p1, p2) = |p2.x - p1.x| + |p2.y - p1.y|.
"""

from collections import deque

def shortestDistance(grid):
    if not grid or not grid[0]:
        return -1
    
    m, n = len(grid), len(grid[0])
    directions = [(0, -1), (-1, 0), (0, 1), (1, 0)]
    
    # Collect building coordinates properly
    buildings = [(i, j) for i in range(m) for j in range(n) if grid[i][j] == 1]
    num_buildings = len(buildings)   
    
    # dist[r][c] is the sum of distances from all buildings to (r, c)
    dist = [[0] * n for _ in range(m)]
    
    # reach[r][c] is... how many buildings reach this cell
    reach = [[0] * n for _ in range(m)]
    
    # BFS (Multistage) from each building
    for bi, bj in buildings:
        queue = deque([(bi, bj, 0)]) # (row, col, distance)
        visited = [[False] * n for _ in range(m)]
        visited[bi][bj] = True
        
        while queue:
            i, j, distance = queue.popleft()
            
            # If this is an empty land (not the starting building)
            # update distance and reach count
            if distance > 0 and grid[i][j] == 0:
                dist[i][j] += distance
                reach[i][j] += 1  # 
            
            # Explore neighbors
            for di, dj in directions:
                ni, nj = i + di, j + dj
                
                # Check bounds and accessibility
                if 0 <= ni < m and 0 <= nj < n and not visited[ni][nj]:
                    # Only traverse empty lands, not buildings nor obstacles
                    if grid[ni][nj] == 0:
                        visited[ni][nj] = True
                        queue.append((ni, nj, distance + 1))
    
    # Find minimum distance among cells reachable from ALL buildings
    min_distance = float('inf')
    for i in range(m):
        for j in range(n):
            # Cell must be empty land and reachable from all buildings
            if grid[i][j] == 0 and reach[i][j] == num_buildings:
                min_distance = min(min_distance, dist[i][j])
        
    return -1 if min_distance == float('inf') else min_distance


grid = [
    [1, 0, 2, 0, 1],
    [0, 0, 0, 0, 0],
    [0, 0, 1, 0, 0]
]

print(shortestDistance(grid)) 
# Output: 7
