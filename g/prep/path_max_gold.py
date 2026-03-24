"""In a gold mine grid of size m x n, each cell in this mine has an integer representing the amount of gold in that cell, 0 if it is empty.

Return the maximum amount of gold you can collect under the conditions:

Every time you are located in a cell you will collect all the gold in that cell.
From your position, you can walk one step to the left, right, up, or down.
You can't visit the same cell more than once.
Never visit a cell with 0 gold.
You can start and stop collecting gold from any position in the grid that has some gold."""
def getMaximumGold(grid: list[list[int]]) -> int:
    if not grid or not grid[0]:
        return 0
    
    m, n = len(grid), len(grid[0])
    directions = [(0, -1), (-1, 0), (0, 1), (1, 0)]
    max_gold = 0
    
    def dfs(i, j, visited, curr_gold):
        nonlocal max_gold
        
        # Add curr gold
        curr_gold += grid[i][j]
        max_gold = max(max_gold, curr_gold)
        
        visited.add((i, j))
        
        for di, dj in directions:
            ni, nj = i + di, j + dj
            if 0 <= ni < m and 0 <= nj < n and grid[ni][nj] > 0 and (ni, nj) not in visited:
                dfs(ni, nj, visited, curr_gold)
        
        visited.remove((i, j))

    for i in range(m):
        for j in range(n):
            if grid[i][j] > 0:
                dfs(i, j, set(), 0)
    
    return max_gold
     
 
grid = [[0,6,0],[5,8,7],[0,9,0]]
print(getMaximumGold(grid))