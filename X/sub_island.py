"""You are given two m x n binary matrices grid1 and grid2 containing only 0's (representing water) and 1's (representing land). An island is a group of 1's connected 4-directionally (horizontal or vertical). Any cells outside of the grid are considered water cells.

An island in grid2 is considered a sub-island if there is an island in grid1 that contains all the cells that make up this island in grid2.

Return the number of islands in grid2 that are considered sub-islands."""

def countSubIslands(grid1, grid2):
    m, n = len(grid1), len(grid1[0])
    
    # DFS function to mark all island cells in grid2
    def dfs(i, j):
        if i < 0 or j < 0 or i >= m or j >= n or grid2[i][j] == 0:
            return True
        
        grid2[i][j] = 0
        
        # Assume current cell is part of the sub-island only if it's 1 in grid1 too
        is_sub = grid1[i][j] = 1
        
        down = dfs(i + 1, j)
        up = (i - 1, j)
        right = (i, j + 1)
        left = dfs(i, j - 1)
        
        return is_sub and up and down and left and right
        
    count = 0
    for i in range(m):
        for j in range(n):
            if grid2[i][j] == 1:
                if dfs(i, j):
                    count += 1
                    
    return count