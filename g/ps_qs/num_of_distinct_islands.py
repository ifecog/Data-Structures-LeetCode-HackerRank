"""You are given an m x n binary matrix grid. An island is a group of 1's (representing land) connected 4-directionally (horizontal or vertical.) You may assume all four edges of the grid are surrounded by water.

An island is considered to be the same as another if and only if one island can be translated (and not rotated or reflected) to equal the other.

Return the number of distinct islands."""

def numDistinctIslands(grid):
    """Return the number of distinct islands in the grid.
    Two islands are distinct if their shapes are different."""
    
    if not grid:
        return 0
    
    m, n = len(grid), len(grid[0])
    visited = set()
    shapes = set()
    
    def dfs(r, c, r0, c0, shape):
        """DFS to explore an island and record its shape using relative coordinates."""
        visited.add((r, c))
        
        # Store relative position from the island's starting cell
        shape.append((r - r0, c - c0))
        
        # Explore 4-directionally
        for dr, dc in [(0, -1), (-1, 0), (0, 1), (1, 0)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1 and (nr, nc) not in visited:
                dfs(nr, nc, r0, c0, shape)
    
    # Find all islands
    for r in range(m):
        for c in range(n):
            if grid[r][c] == 1 and (r, c) not in visited:
                shape = []
                dfs(r, c, r, c, shape)  # r0, c0 = starting position
                shapes.add(tuple(shape))  # Store shape as tuple for hashing
    
    # Number of distinct shapes
    return len(shapes)


# Example usage
grid = [[1,1,0,1,1],[1,0,0,0,0],[0,0,0,0,1],[1,1,0,1,1]]
print(numDistinctIslands(grid))  # Output: 3