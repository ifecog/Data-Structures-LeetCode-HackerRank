"""You are given an m x n integer array grid where grid[i][j] could be:

1 representing the starting square. There is exactly one starting square.
2 representing the ending square. There is exactly one ending square.
0 representing empty squares we can walk over.
-1 representing obstacles that we cannot walk over.
Return the number of 4-directional walks from the starting square to the ending square, that walk over every non-obstacle square exactly once."""

def uniquePathsIII(grid):
    m, n = len(grid), len(grid[0])
    
    total_cells = 0
    start_x = start_y = 0
    
    # Count total non-obstacle cells and find start
    for i in range(m):
        for j in range(n):
            if grid[i][j] != -1:
                total_cells += 1
            if grid[i][j] == 1:
                start_x, start_y = i, j
    
    def dfs(i, j, visited_count):
        if not (0 <= i < m and 0 <= j < n):
            return 0
        
        if grid[i][j] == -1:
            return 0        
        if grid[i][j] == 2:
            return 1 if visited_count == total_cells else 0
        
        paths = 0
        
        temp, grid[i][j] = grid[i][j], -1
                
        paths += dfs(i-1, j, visited_count + 1)
        paths += dfs(i+1, j, visited_count + 1)
        paths += dfs(i, j-1, visited_count + 1)
        paths += dfs(i, j+1, visited_count + 1)

        grid[i][j] = temp
        
        return paths
    
    return dfs(start_x, start_y, 1)


grid = [[1,0,0,0],[0,0,0,0],[0,0,2,-1]]
print(uniquePathsIII(grid))