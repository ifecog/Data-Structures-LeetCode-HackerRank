"""Given an m x n 2D binary grid grid which represents a map of '1's (land) and '0's (water), return the number of islands.

An island is surrounded by water and is formed by connecting adjacent lands horizontally or vertically. You may assume all four edges of the grid are all surrounded by water."""

def numIslands(grid):
    if not grid or not grid[0]:
        return 0
    
    m, n = len(grid), len(grid[0])
    island_count = 0
    
    def dfs(i, j):
        if not (0 <= i < m and 0 <= j < n) or grid[i][j] == '0':
            return
        
        grid[i][j] = '0'
        
        dfs(i + 1, j)
        dfs(i - 1, j)
        dfs(i, j + 1)
        dfs(i, j - 1)
        
    for i in range(m):
        for j in range(n):
            if grid[i][j] == '1':
                island_count += 1
                dfs(i, j)
    
    return island_count


# Example usage
grid = [
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]
]
print(numIslands(grid))