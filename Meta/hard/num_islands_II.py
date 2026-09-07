"""You are given an empty 2D binary grid grid of size m x n. The grid represents a map where 0's represent water and 1's represent land. Initially, all the cells of grid are water cells (i.e., all the cells are 0's).

We may perform an add land operation which turns the water at position into a land. You are given an array positions where positions[i] = [ri, ci] is the position (ri, ci) at which we should operate the ith operation.

Return an array of integers answer where answer[i] is the number of islands after turning the cell (ri, ci) into a land.

An island is surrounded by water and is formed by connecting adjacent lands horizontally or vertically. You may assume all four edges of the grid are all surrounded by water"""

def numIslands2(m: int, n: int, positions: list[list[int]]) -> list[int]:
    """Return number of islands after each land addition using Union-Find."""
    
    # DSU data structures
    parent = {}
    rank = {}
    grid = [[0] * n for _ in range(m)]
    num_islands = 0
    result = []
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    def get_id(i: int, j: int) -> int:
        return i * n + j
    
    def find(x: int) -> int:
        """Find with path compression."""
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]
    
    def union(x: int, y: int) -> None:
        """Union by rank. Decrements island count when merging."""
        nonlocal num_islands
        
        px, py = find(x), find(y)
        if px == py:
            return
        
        # Union by rank
        if rank[px] < rank[py]:
            parent[px] = py
        elif rank[px] > rank[py]:
            parent[py] = px
        else:
            parent[py] = px
            rank[px] += 1
        
        num_islands -= 1
    
    # Process each position
    for i, j in positions:
        # Skip if already land
        if grid[i][j] == 1:
            result.append(num_islands)
            continue
        
        # Add new land
        grid[i][j] = 1
        curr_id = get_id(i, j)
        parent[curr_id] = curr_id
        rank[curr_id] = 0
        num_islands += 1
        
        # Check neighbors
        for di, dj in directions:
            ni, nj = i + di, j + dj
            if 0 <= ni < m and 0 <= nj < n and grid[ni][nj] == 1:
                neighbor_id = get_id(ni, nj)
                union(curr_id, neighbor_id)
        
        result.append(num_islands)
    
    return result

m = 3
n = 3
positions = [[0,0],[0,1],[1,2],[2,1]]
print(numIslands2(m, n, positions))