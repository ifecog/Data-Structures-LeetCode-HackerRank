"""Given an m x n binary matrix mat, return the distance of the nearest 0 for each cell.

The distance between two cells sharing a common edge is 1."""

from collections import deque


def shortestDistance(grid):
    if not grid or not grid[0]:
        return 0
    
    m, n = len(grid), len(grid[0])
    distance = [[float('inf')] * n for _ in range(m)]
    
    queue = deque()
    for i in range(m):
        for j in range(n):
            if grid[i][j] == 0:
                distance[i][j] = 0
                queue.append((i, j))
                
    directions = [(0, -1), (-1, 0), (0, 1), (1, 0)]
    while queue:
        i, j = queue.popleft()
        
        for di, dj in directions:
            ni, nj = i + di, j + dj
            
            if 0 <= ni < m and 0 <= nj < n and distance[ni][nj] > distance[i][j] + 1:
                distance[ni][nj] = distance[i][j] + 1
                queue.append((ni, nj))
                
    return distance

mat = [[0,0,0],[0,1,0],[1,1,1]]

print(shortestDistance(mat))