"""In a given grid, each cell can have one of three values:

    the value 0 representing an empty cell;
    the value 1 representing a fresh orange;
    the value 2 representing a rotten orange.

Every minute, any fresh orange that is adjacent (4-directionally) to a rotten orange becomes rotten.

Return the minimum number of minutes that must elapse until no cell has a fresh orange.  If this is impossible, return -1 instead."""

from collections import deque

DIRECTIONS = [(0, 1), (1, 0), (0, -1), (-1, 0)]

def orangesRotting(grid):
    rows, cols = len(grid), len(grid[0])
    
    fresh_count = 0
    q = deque()
    
    # Seed: all rotten oranges at minute 0, count all fresh
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                q.append((r, c, 0))
            elif grid[r][c] == 1:
                fresh_count += 1
    
    minutes_elapsed = 0
    
    while q:
        r, c, minute = q.popleft()
        minutes_elapsed = max(minutes_elapsed, minute)
        
        for dr, dc in DIRECTIONS:
            nr, nc = r + dr, c + dc
            
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                grid[nr][nc] = 2       # mark rotten immediately
                fresh_count -= 1
                q.append((nr, nc, minute + 1))
    
    return minutes_elapsed if fresh_count == 0 else -1


# Example usage
grid1 = [
    [2, 1, 1],
    [1, 1, 0],
    [0, 1, 1]
]
print(rottingOranges(grid1))