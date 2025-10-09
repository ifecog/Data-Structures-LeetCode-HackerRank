"""
505. The Maze II

There is a ball in a maze with empty spaces and walls. The ball can go through empty spaces by rolling up, down, left or right, but it won't stop rolling until hitting a wall. When the ball stops, it could choose the next direction.

Given the ball's start position, the destination and the maze, find the shortest distance for the ball to stop at the destination. The distance is defined by the number of empty spaces traveled by the ball from the start position (excluded) to the destination (included). If the ball cannot stop at the destination, return -1.

The maze is represented by a binary 2D array. 1 means the wall and 0 means the empty space. You may assume that the borders of the maze are all walls. The start and destination coordinates are represented by row and column indexes."""

import heapq

def shortestDistance(maze, start, destination):
    m, n = len(maze), len(maze[0])
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    i, j = start[0], start[1]
    heap = [(0, i, j)]
    
    visited = [[float('inf')] * n for _ in range(m)]
    visited[i][j] = 0
    
    while heap:
        dist, x, y = heapq.heappop(heap)
        
        if [x, y] == destination:
            return dist
        
        for dx, dy in directions:
            nx, ny = x, y
            steps = 0
            
            # Roll the ball until hitting a wall
            while 0 <= nx + dx < m and 0 <= ny + dy < n and maze[nx + dx][ny + dy] == 0:
                nx += dx
                ny += dy
                steps += 1
                
            # Only push if this path to (nx, ny) is shorter than any seen before
            if dist + steps < visited[nx][ny]:
                visited[nx][ny] = dist + steps
                heapq.heappush(heap, (dist + steps, nx, ny))
                
        
    return -1
                
# Example usage
maze = [
    [0, 0, 1, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 1, 0],
    [1, 1, 0, 1, 1],
    [0, 0, 0, 0, 0]
]

start = [0, 4]
destination = [4, 4]

print(shortestDistance(maze, start, destination))  # ✅ Output: 12
