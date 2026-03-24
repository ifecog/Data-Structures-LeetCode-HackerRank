"""An n x n grid is composed of 1 x 1 squares where each 1 x 1 square consists of a '/', '\', or blank space ' '. These characters divide the square into contiguous regions.

Given the grid grid represented as a string array, return the number of regions.

Note that backslash characters are escaped, so a '\' is represented as '\\'.
"""

def regionBySlashes(grid):
    n = len(grid)
    size = n * 3
    
    # Expanded grid
    expanded = [[0] * size for _ in range(size)]
    # print(expanded)
    
    # Mark walls
    for i in range(n):
        for j in range(n):
            if grid[i][j] == '/':
                expanded[i*3 + 0][j*3 + 2] = 1
                expanded[i*3 + 1][j*3 + 1] = 1
                expanded[i*3 + 2][j*3 + 0] = 1
            elif grid[i][j] == '\\':
                expanded[i*3 + 0][j*3 + 0] = 1
                expanded[i*3 + 1][j*3 + 1] = 1
                expanded[i*3 + 2][j*3 + 2] = 1
                
    # DFS to count regions
    def dfs(r, c):
        if not (0 <= r < size and 0 <= c < size) or expanded[r][c] == 1:
            return
        expanded[r][c] = 1
        
        dfs(r-1, c)
        dfs(r+1, c)
        dfs(r, c-1)
        dfs(r, c+1)
        
    regions = 0
    for i in range(size):
        for j in range(size):
            if expanded[i][j] == 0:
                regions += 1
                dfs(i, j)
    
    return regions

grid = [" /","/ "]
print(regionBySlashes(grid))