"""Given an m x n grid. Each cell of the grid has a sign pointing to the next cell you should visit if you are currently in this cell. The sign of grid[i][j] can be:

1 which means go to the cell to the right. (i.e go from grid[i][j] to grid[i][j + 1])
2 which means go to the cell to the left. (i.e go from grid[i][j] to grid[i][j - 1])
3 which means go to the lower cell. (i.e go from grid[i][j] to grid[i + 1][j])
4 which means go to the upper cell. (i.e go from grid[i][j] to grid[i - 1][j])
Notice that there could be some signs on the cells of the grid that point outside the grid.

You will initially start at the upper left cell (0, 0). A valid path in the grid is a path that starts from the upper left cell (0, 0) and ends at the bottom-right cell (m - 1, n - 1) following the signs on the grid. The valid path does not have to be the shortest.

You can modify the sign on a cell with cost = 1. You can modify the sign on a cell one time only.

Return the minimum cost to make the grid have at least one valid path."""

from collections import deque


def minCost(grid):
    m, n = len(grid), len(grid[0])
    dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    
    # dist[i][j] is the minumum change to reach cell i, j
    dist = [[float("inf")] * n for _ in  range(m)]
    dist[0][0] = 0
    
    queue = deque([(0, 0)])
    
    while queue:
        r, c = queue.popleft()
        
        if r == m - 1 and c == n - 1:
            return dist[r][c]

        for i, (dr, dc) in enumerate(dirs):
            nr, nc = r + dr, c + dc
            
            if 0 <= nr < m and 0 <= nc < n:
                # If arrow points ->, cost is 0 else 1
                cost = 0 if grid[r][c] == i + 1 else 1
                
                new_dist = dist[r][c] + cost
                                
                if new_dist < dist[nr][nc]:
                    dist[nr][nc] = new_dist
                
                    if cost == 0:
                        queue.appendleft((nr, nc))
                    else:
                        queue.append((nr, nc))
    
    return dist[m-1][n-1]
                    

grid = [[1,1,1,1,1],
        [2,2,2,2,2],
        [1,1,1,1,1],
        [2,2,2,2,2],
        [1,1,1,1,1]]
print(minCost(grid))