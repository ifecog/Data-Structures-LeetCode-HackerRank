"""You are given an empty 2D binary grid grid of size m x n. The grid represents a map where 0's represent water and 1's represent land. Initially, all the cells of grid are water cells (i.e., all the cells are 0's).

We may perform an add land operation which turns the water at position into a land. You are given an array positions where positions[i] = [ri, ci] is the position (ri, ci) at which we should operate the ith operation.

Return an array of integers answer where answer[i] is the number of islands after turning the cell (ri, ci) into a land.

An island is surrounded by water and is formed by connecting adjacent lands horizontally or vertically. You may assume all four edges of the grid are all surrounded by water"""

def numIslands2(m: int, n: int, positions: list[list[int]]) -> list[int]:
    grid = [[0] * n for _ in range(m)]
    parent = {}
    rank = {}
    num_islands = 0
    res = []
    
    def get_id(i, j):
        return i * n + j
    
    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]
    
    def union(x, y):
        nonlocal num_islands
        
        px, py = find(x), find(y)
        if px == py:
            return
        
        if rank[px] < rank[py]:
            parent[px] = py
        elif rank[px] > rank[py]:
            parent[py] = px
        else:
            parent[py] = px
            rank[px] += 1
        num_islands -= 1
        
    directions = [(0, -1), (-1, 0), (0, 1), (1, 0)]

    for i, j in positions:
        if grid[i][j] == 1:
            res.append(num_islands)
            continue
        
        grid[i][j] = 1
        idx = get_id(i, j)
        parent[idx] = idx
        rank[idx] = 0
        num_islands += 1
        
        for di, dj in directions:
            ni, nj = i + di, j + dj
            
            if 0 <= ni < m and 0 <= nj < n and grid[ni][nj] == 1:
                neighbor_idx = get_id(ni , nj)
                union(idx, neighbor_idx)
        
        res.append(num_islands)
    
    return res
    

m = 3
n = 3
positions = [[0,0],[0,1],[1,2],[2,1]]
print(numIslands2(m, n, positions))