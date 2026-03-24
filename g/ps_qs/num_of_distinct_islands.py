"""You are given an m x n binary matrix grid. An island is a group of 1's (representing land) connected 4-directionally (horizontal or vertical.) You may assume all four edges of the grid are surrounded by water.

An island is considered to be the same as another if and only if one island can be translated (and not rotated or reflected) to equal the other.

Return the number of distinct islands."""

def numDistinctIslands(grid):
    if not grid:
        return 0
    
    m, n = len(grid), len(grid[0])
    directions = [(0, -1), (-1, 0), (0, 1), (1, 0)]
    visited = set()
    shapes = set()
    
    def dfs(r, c, r0, c0, shape):
        visited.add((r, c))
        
        # Store relative position
        shape.append((r - r0, c - c0))
        
        for dr, dc in directions:
            nr, nc = r+dr, c+dc
            if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1 and (nr, nc) not in visited:
                dfs(nr, nc, r0, c0, shape)
        
    for r in range(m):
        for c in range(n):
            if grid[r][c] == 1 and (r, c) not in visited:
                shape = []
                dfs(r, c, r, c, shape)
                
                shapes.add(tuple(shape))
    
    return len(shapes)

grid = [[1,1,0,1,1],[1,0,0,0,0],[0,0,0,0,1],[1,1,0,1,1]]
print(numDistinctIslands(grid))