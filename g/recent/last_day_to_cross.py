"""There is a 1-based binary matrix where 0 represents land and 1 represents water. You are given integers row and col representing the number of rows and columns in the matrix, respectively.

Initially on day 0, the entire matrix is land. However, each day a new cell becomes flooded with water. You are given a 1-based 2D array cells, where cells[i] = [ri, ci] represents that on the ith day, the cell on the rith row and cith column (1-based coordinates) will be covered with water (i.e., changed to 1).

You want to find the last day that it is possible to walk from the top to the bottom by only walking on land cells. You can start from any cell in the top row and end at any cell in the bottom row. You can only travel in the four cardinal directions (left, right, up, and down).

Return the last day where it is possible to walk from the top to the bottom by only walking on land cells."""

class DSU:
    def __init__(self, n):
        self.n = n
        self.parent = list(range(n))
        self.rank = [0] * n
    
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        px, py = self.find(x), self.find(y)
        if px == py:
            return
        
        if self.rank[px] < self.rank[py]:
            self.parent[px] = py
        elif self.rank[px] > self.rank[py]:
            self.parent[py] = px
        else:
            self.parent[py] = px
            self.rank[px] += 1


def latestDayToCross(row: int, col: int, cells: list[list[int]]) -> int:
    total = row * col
    TOP = total
    BOTTOM = total + 1
    
    uf = DSU(total + 2)
    grid = [[1] * col for _ in range(row)]
    directions = [(0, -1), (-1, 0), (0, 1), (1, 0)]
    
    def idx(r, c):
        return r * col + c
    
    # Reverse days
    for day in range(len(cells) - 1, -1, -1):
        r, c = cells[day]
        r -= 1
        c -= 1
        grid[r][c] = 0 # make land
        curr = idx(r, c)
        
        # Connect neighbors
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < row and 0 <= nc < col and grid[nr][nc] == 0:
                neigh = idx(nr, nc)
                uf.union(curr, neigh)
        
        # Connect top/bottom
        if r == 0:
            uf.union(curr, TOP)
        if r == row - 1:
            uf.union(curr, BOTTOM)
            
        # Check connectivity
        if uf.find(TOP) == uf.find(BOTTOM):
            return day
    
    return 0


row = 2
col = 2
cells = [[1,1],[2,1],[1,2],[2,2]]
print(latestDayToCross(row, col, cells))