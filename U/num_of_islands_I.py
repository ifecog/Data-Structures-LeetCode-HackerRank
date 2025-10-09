"""Given an m x n 2D binary grid grid which represents a map of '1's (land) and '0's (water), return the number of islands.

An island is surrounded by water and is formed by connecting adjacent lands horizontally or vertically. You may assume all four edges of the grid are all surrounded by water."""

def numIslands(grid):
    # Get the number of rows and columns in the grid
    m, n = len(grid), len(grid[0])
    
    # Initialize the number of islands to 0
    island_count = 0
    
    # Depth-First Search to mark connected land as visited
    def dfs(i, j):
        # If the current cell is out of bounds or water ('0'), return
        if i < 0 or j < 0 or i >= m or j >= n or grid[i][j] == '0':
            return False
        
        # Mark the current land cell as visited by setting it to '0'
        grid[i][j] = '0'
        
        # Recursively call DFS in all four directions (up, down, left, right)
        dfs(i + 1, j)  # down
        dfs(i - 1, j)  # up
        dfs(i, j + 1)  # right
        dfs(i, j - 1)  # left
        
        return True
        
    # Iterate through every cell in the grid
    for i in range(m):
        for j in range(n):
            # If the cell is land ('1'), it's a new island
            if grid[i][j] == '1':
                island_count += 1      # Count the new island
                dfs(i, j)              # Use DFS to mark the entire island as visited
    
    return island_count


# Example usage
grid = [
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]
]
print(numIslands(grid))