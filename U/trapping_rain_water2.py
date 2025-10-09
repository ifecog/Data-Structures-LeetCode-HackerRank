"""Given an m x n integer matrix heightMap representing the height of each unit cell in a 2D elevation map, return the volume of water it can trap after raining."""

import heapq

def trapRainWater(heightMap):
    if not heightMap or not heightMap[0]:
        return 0
    
    m, n = len(heightMap), len(heightMap[0])
    visited = [[False] * n for _ in range(m)]
    heap = []
    
    # Push all boundary cells into a min heap because water can leak from the edges
    for i in range(m):
        for j in range(n):
            if i == 0 or i == m - 1 or j == 0 or j == n - 1:
                heapq.heappush(heap, (heightMap[i][j], i, j))
                visited[i][j] = True
                
    directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]
    water_trapped = 0
    
    while heap:
        height, x, y = heapq.heappop(heap)
        
        # Explore neighbors
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            if 0 <= nx < m and 0 <= ny < n and not visited[nx][ny]:
                visited[nx][ny] = True
                
                neighbor_height = heightMap[nx][ny]
                water = max(0, height - neighbor_height)
                water_trapped += water
                
                # Push the neighbor with the max height into the heap
                heapq.heappush(heap, (max(height, neighbor_height), nx, ny))
    
    return water_trapped


# Example usage
heightMap = [[3,3,3,3,3],[3,2,2,2,3],[3,2,1,2,3],[3,2,2,2,3],[3,3,3,3,3]]
print(trapRainWater(heightMap))
