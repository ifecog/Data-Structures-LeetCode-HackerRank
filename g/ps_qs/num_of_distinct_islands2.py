"""You are given an m x n binary matrix grid. An island is a group of 1's (representing land) connected 4-directionally (horizontal or vertical.) You may assume all four edges of the grid are surrounded by water.

An island is considered to be the same as another if they have the same shape, or have the same shape after rotation (90, 180, or 270 degrees only) or reflection (left/right direction or up/down direction).

Return the number of distinct islands."""

def numDistinctIslands(grid):
    """Return the number of distinct islands considering rotations and reflections.
    Two islands are considered the same if one can be transformed into the other
    by rotation (0°, 90°, 180°, 270°) or reflection."""
    
    if not grid:
        return 0
    
    m, n = len(grid), len(grid[0])
    directions = [(0, -1), (-1, 0), (0, 1), (1, 0)]
    visited = set()
    shapes = set()
    
    def dfs(r, c, shape):
        """DFS to collect absolute coordinates of an island."""
        visited.add((r, c))
        shape.append((r, c))  # Store absolute coordinates
        
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1 and (nr, nc) not in visited:
                dfs(nr, nc, shape)
    
    def normalize(shape):
        """Normalize a shape by considering all 8 transformations (rotations + reflections).
        Returns the canonical (minimum) representation."""
        
        forms = []
        
        # Generate 8 transformations: 4 rotations + 4 reflections
        # k=0-3: rotations (0°, 90°, 180°, 270°)
        # k=4-7: reflections across axes + rotations
        for k in range(8):
            transformed = []
            
            for x, y in shape:
                if k == 0:      tx, ty = x, y           # identity
                elif k == 1:    tx, ty = x, -y          # reflect across x-axis
                elif k == 2:    tx, ty = -x, y          # reflect across y-axis
                elif k == 3:    tx, ty = -x, -y         # 180° rotation
                elif k == 4:    tx, ty = y, x           # reflect across y=x
                elif k == 5:    tx, ty = y, -x          # 270° rotation
                elif k == 6:    tx, ty = -y, x          # 90° rotation
                else:           tx, ty = -y, -x         # reflect across y=-x
                
                transformed.append((tx, ty))
            
            # Sort coordinates for deterministic ordering
            transformed.sort()
            
            # Shift to origin so shapes are position-independent
            min_x, min_y = transformed[0]
            normalized = [(x - min_x, y - min_y) for x, y in transformed]
            
            forms.append(normalized)
        
        # Return the smallest transformation as canonical representation
        return min(forms)
    
    # Find all islands
    for r in range(m):
        for c in range(n):
            if grid[r][c] == 1 and (r, c) not in visited:
                shape = []
                dfs(r, c, shape)
                # Normalize shape to handle rotations/reflections
                shapes.add(tuple(normalize(shape)))
    
    # Number of distinct shapes under transformations
    return len(shapes)


# Example usage
grid = [
    [1,1,0,0],
    [1,0,0,0],
    [0,0,0,0],
    [0,0,1,1],
    [0,0,1,0]
]

print(numDistinctIslands(grid))  # Output: 1 (both islands are the same shape)