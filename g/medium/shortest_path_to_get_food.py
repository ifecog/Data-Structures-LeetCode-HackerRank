"""You are starving and you want to eat food as quickly as possible. You want to find the shortest path to arrive at a food cell.

You are given an m x n character matrix, grid, of these different types of cells:

'*' is your location. There is exactly one '*' cell.
'#' is a food cell. There may be multiple food cells.
'O' is free space, and you can travel through these cells.
'X' is an obstacle, and you cannot travel through these cells.
Return the length of the shortest path for you to reach any food cell. If there is no path for you to reach food, return -1."""
from collections import deque

def getFood(grid: list[list[str]]) -> int:
    if not grid:
        return -1
    
    m, n = len(grid), len(grid[0])
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    # Find start
    start = None
    for i in range(m):
        for j in range(n):
            if grid[i][j] == "*":
                start = (i, j)
                break
        if start:
            break
    
    if not start:
        return -1
    
    queue = deque([(*start, 0)])
    visited = {start}
    
    while queue:
        i, j, dist = queue.popleft()
        
        for di, dj in directions:
            ni, nj = i+di, j+dj
            if 0 <= ni < m and 0 <= nj < n and (ni, nj) not in visited:
                cell = grid[ni][nj]
                
                if cell == "#":
                    return dist + 1

                if cell == "O":
                    visited.add((ni, nj))
                    queue.append((ni, nj, dist + 1))
    
    return -1


grid = [["X","X","X","X","X","X"],["X","*","O","O","O","X"],["X","O","O","#","O","X"],["X","X","X","X","X","X"]]
print(getFood(grid))