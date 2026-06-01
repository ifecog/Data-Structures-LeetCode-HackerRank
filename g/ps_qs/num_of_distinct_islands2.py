"""You are given an m x n binary matrix grid. An island is a group of 1's (representing land) connected 4-directionally (horizontal or vertical.) You may assume all four edges of the grid are surrounded by water.

An island is considered to be the same as another if they have the same shape, or have the same shape after rotation (90, 180, or 270 degrees only) or reflection (left/right direction or up/down direction).

Return the number of distinct islands."""

def numDistinctIslands(grid):
    if not grid:
        return 0
    
    m, n = len(grid), len(grid[0])
    directions = [(0, -1), (-1, 0), (0, 1), (1, 0)]
    visited = set()
    shapes = set()
    
    def dfs(r, c, shape):
        visited.add((r, c))
        shape.append((r, c)) # store absolute coordinates
        
        for dr, dc in directions:
            nr, nc = r+dr, c+dc
            if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1 and (nr, nc) not in visited:
                dfs(nr, nc, shape)
    
    def normalize(shape):
        forms = []
        
        # Generate 8 transformations
        for k in range(8):
            transformed = []
            
            for x, y in shape:
                if k == 0:      tx, ty = x, y
                elif k == 1:    tx, ty = x, -y
                elif k == 2:    tx, ty = -x, y
                elif k == 3:    tx, ty = -x, -y
                elif k == 4:    tx, ty = y, x
                elif k == 5:    tx, ty = y, -x
                elif k == 6:    tx, ty = -y, x
                else:           tx, ty = -y, -x
                
                transformed.append((tx, ty))

            # Sort coordinates
            transformed.sort()
            
            # Shift to origin
            min_x, min_y = transformed[0]
            normalized = [(x - min_x, y - min_y) for x, y in transformed]
            
            forms.append(normalized)
        
        # Return canonical smallest value
        return min(forms)
    
    for r in range(m):
        for c in range(n):
            if grid[r][c] == 1 and (r, c) not in visited:
                shape = []
                dfs(r, c, shape)
                shapes.add(tuple(normalize(shape)))
    
    return len(shapes)


grid = [
    [1,1,0,0],
    [1,0,0,0],
    [0,0,0,0],
    [0,0,1,1],
    [0,0,1,0]
]

print(numDistinctIslands(grid))