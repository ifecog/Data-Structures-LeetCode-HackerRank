"""In a given grid, each cell can have one of three values:

    the value 0 representing an empty cell;
    the value 1 representing a fresh orange;
    the value 2 representing a rotten orange.

Every minute, any fresh orange that is adjacent (4-directionally) to a rotten orange becomes rotten.

Return the minimum number of minutes that must elapse until no cell has a fresh orange.  If this is impossible, return -1 instead."""

from collections import deque

def rottingOranges(grid):
    m, n = len(grid), len(grid[0])
    directions = [
        (0, -1), (-1, 0), (0, 1), (1, 0)
    ]
    
    fresh_oranges = 0
    queue = deque()
    for i in range(m):
        for j in range(n):
            if grid[i][j] == 2:
                queue.append((i, j, 0))
            elif grid[i][j] == 1:
                fresh_oranges += 1
    
    min_minutes = 0
    while queue:
        i, j, minutes = queue.popleft()
        min_minutes = max(min_minutes, minutes)
        
        for di, dj in directions:
            ni, nj = i + di, j + dj
            
            if 0 <= ni < m and 0 <= nj < n and grid[ni][nj] == 1:
                grid[ni][nj] = 2
                fresh_oranges -= 1
                queue.append((ni, nj, minutes + 1))
                    
    return min_minutes if fresh_oranges == 0 else -1

# Example usage
grid1 = [
    [2, 1, 1],
    [1, 1, 0],
    [0, 1, 1]
]

print(rottingOranges(grid1))