"""You are given a m x n 2D grid initialized with these three possible values.

    -1 - A wall or an obstacle.
    0 - A gate.
    INF - Infinity means an empty room. We use the value 231 - 1 = 2147483647 to represent INF as you may assume that the distance to a gate is less than 2147483647.

Fill each empty room with the distance to its nearest gate. If it is impossible to reach a gate, it should be filled with INF."""

from collections import deque

def wallsAndGates(rooms):
    if not rooms or not rooms[0]:
        return
    
    m, n = len(rooms), len(rooms[0])
    INF = 2147483647
    
    # 1. Add all gates to the queue
    queue = deque()
    for i in range(m):
        for j in range(n):
            if rooms[i][j] == 0:
                queue.append((i, j))
                
    directions = [(0, -1), (-1, 0), (0, 1), (1, 0)]
    
    while queue:
        x, y = queue.popleft()
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            # If neighbor is within the boundary and is an empty room, update the the cell with the distance
            if 0 <= nx < m and 0 <= ny < n and rooms[nx][ny] == INF:
                rooms[nx][ny] = rooms[x][y] + 1
                queue.append((nx, ny))
    
    return []
            
# 🧠 Example Usage:
INF = 2147483647
rooms = [
    [INF,  -1,   0,  INF],
    [INF, INF, INF,  -1],
    [INF,  -1, INF,  -1],
    [0,    -1, INF, INF]
]

wallsAndGates(rooms)

print("\nAfter filling with distances:")
for row in rooms:
    print(row)