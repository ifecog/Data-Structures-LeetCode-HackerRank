"""
490. The Maze

There is a ball in a maze with empty spaces and walls. The ball can go through empty spaces by rolling up, down, left or right, but it won't stop rolling until hitting a wall. When the ball stops, it could choose the next direction.

Given the ball's start position, the destination and the maze, determine whether the ball could stop at the destination.

The maze is represented by a binary 2D array. 1 means the wall and 0 means the empty space. You may assume that the borders of the maze are all walls. The start and destination coordinates are represented by row and column indexes."""

from collections import deque

def hasPath(maze, start, destination):
    m, n = len(maze), len(maze[0])
    visited = set()
    queue = deque([tuple(start)])
    
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    while queue:
        i, j = queue.popleft()
        
        if [i, j] == destination:
            return True
        
        if (i, j) in visited:
            continue
        visited.add((i, j))
        
        for di, dj in directions:
            ni, nj = i, j
            
            # Roll in (di, dj) direction until hitting a wall
            while 0 <= ni + di < m and 0 <= nj + dj < n and maze[ni + di][nj + dj] == 0:
                ni += di
                nj += dj
                
            queue.append((ni, nj))
    
    return False

# ✅ Example Usage
maze = [
    [0, 0, 1, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 1, 0],
    [1, 1, 0, 1, 1],
    [0, 0, 0, 0, 0]
]

start = [0, 4]
destination = [4, 4]

print(hasPath(maze, start, destination))