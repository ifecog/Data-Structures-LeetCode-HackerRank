"""Given an m x n matrix grid where each cell is either a wall 'W', an enemy 'E' or empty '0', return the maximum enemies you can kill using one bomb. You can only place the bomb in an empty cell.

The bomb kills all the enemies in the same row and column from the planted point until it hits the wall since it is too strong to be destroyed."""

def maxKilledEnemies(grid):
    if not grid:
        return 0
    
    m, n = len(grid), len(grid[0])
    max_kill = 0
    
    row_hits = 0
    col_hits = [0] * n
    
    for i in range(m):
        for j in range(n):
            # Recalculate row hits if at start or after a wall
            if j == 0 or grid[i][j-1] == 'W':
                row_hits = 0
                
                k = j                
                while k < n and grid[i][k] != 'W':
                    if grid[i][k] == 'E':
                        row_hits += 1
                    k += 1
                    
            # Recalculate column hits if at top or after a wall
            if i == 0 or grid[i-1][j] == 'W':
                col_hits[j] = 0
                
                k = i
                while k < m and grid[k][j] != 'W':
                    if grid[k][j] == 'E':
                        col_hits[j] += 1
                    k += 1
                    
            # Place bomb only on empty cell
            if grid[i][j] == '0':
                max_kill = max(max_kill, row_hits + col_hits[j])
    
    return max_kill

grid = [["0","E","0","W"]]
print(maxKilledEnemies(grid))