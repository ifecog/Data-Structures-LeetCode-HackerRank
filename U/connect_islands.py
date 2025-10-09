"""
    You are given an n x n binary matrix grid where 1 represents land and 0 represents water.

    An island is a 4-directionally connected group of 1's not connected to any other 1's. There are exactly two islands in grid.

    You may change 0's to 1's to connect the two islands to form one island.

    Return the smallest number of 0's you must flip to connect the two islands.

    Args:
        grid (int): N X N Matrix

    Returns:
        int:  Smallest number of 0's you must flip to connect the two islands.
"""

from collections import deque

def shortestBridge(grid):
    n = len(grid)
    # Identify the 2 islands using DFS. Start with 2 since 1 is already in use
    label = 2
    directions = [(0, -1), (-1, 0), (0, 1), (1, 0)]
    
    # DFS function to mark all the cells of an island with unique identifiers
    def dfs(i, j, current_label):
        if not (0 <= i < n and 0 <= j < n) or grid[i][j] != 1:
            return
        grid[i][j] = current_label
        
        for di, dj in directions:
            dfs(i + di, j + dj, current_label)
            
    for i in range(n):
        for j in range(n):
            if grid[i][j] == 1:
                dfs(i, j, label)
                label += 1
                
    # Queue in the identified islands
    queue = deque()
    for i in range(n):
        for j in range(n):
            if grid[i][j] == 2:
                queue.append((i, j, 0))
                
    # Perform BFS
    while queue:
        i, j, flips = queue.popleft()
        
        for di, dj in directions:
            ni, nj = i + di, j + dj
            
            if 0 <= ni < n and 0 <= nj < n:
                if grid[ni][nj] == 3:
                    return flips
                elif grid[ni][nj] == 0:
                    grid[ni][nj] = 2
                    queue.append((ni, nj, flips + 1))
                    
    return -1

grid = [
    [1, 1, 0, 0, 0],
    [1, 0, 0, 0, 1],
    [0, 0, 0, 1, 1],
    [0, 0, 0, 0, 0],
]

print(shortestBridge(grid))