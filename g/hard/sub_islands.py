def countSubIslands(grid1, grid2):
    """Return the number of islands in grid2 that are completely contained within an island in grid1.
    A sub-island means every cell of the island in grid2 is also land (1) in grid1."""
    
    if not grid1 or not grid2:
        return 0
    
    m, n = len(grid1), len(grid1[0])
    sub_island_count = 0

    def dfs(i, j):
        """DFS to explore an island in grid2. Returns True if this island is a sub-island."""
        # Base case: out of bounds or water in grid2
        if i < 0 or j < 0 or i >= m or j >= n or grid2[i][j] != 1:
            return True
        
        # Mark as visited by setting to 0
        grid2[i][j] = 0

        # Check if current cell is land in grid1
        is_sub = grid1[i][j] == 1

        # Explore all 4 directions - ALL must be True for sub-island
        up = dfs(i - 1, j)
        down = dfs(i + 1, j)
        left = dfs(i, j - 1)
        right = dfs(i, j + 1)

        # Current cell AND all connected cells must be land in grid1
        return is_sub and up and down and left and right

    # Find all islands in grid2
    for i in range(m):
        for j in range(n):
            if grid2[i][j] == 1:
                # If this island is a sub-island, increment count
                if dfs(i, j):
                    sub_island_count += 1

    return sub_island_count


# Example usage
grid1 = [[1,1,1,0,0],[0,1,1,1,1],[0,0,0,0,0],[1,0,0,0,0],[1,1,0,1,1]]
grid2 = [[1,1,1,0,0],[0,0,1,1,1],[0,1,0,0,0],[1,0,1,1,0],[0,1,0,1,0]]
print(countSubIslands(grid1, grid2))  # Output: 3