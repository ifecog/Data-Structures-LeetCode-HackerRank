"""Given an m x n binary matrix mat, return the distance of the nearest 0 for each cell.

The distance between two cells sharing a common edge is 1."""

from collections import deque

def updateMatrix(mat):
    if not mat or not mat[0]:
        return 0
    
    m, n = len(mat), len(mat[0])
    distance = [[float('inf')] * n for _ in range(m)]
    
    queue = deque()
    for i in range(m):
        for j in range(n):
            if mat[i][j] == 0:
                distance[i][j] = 0
                queue.append((i, j))
                
    directions = [(0, -1), (-1, 0), (0, 1), (1, 0)]
    while queue:
        x, y = queue.popleft()
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            if 0 <= nx < m and 0 <= ny < n and distance[nx][ny] > distance[x][y] + 1:
                distance[nx][ny] = distance[x][y] + 1
                queue.append((nx, ny))
                
    return distance

mat = [[0,0,0],[0,1,0],[1,1,1]]
print(updateMatrix(mat))
    