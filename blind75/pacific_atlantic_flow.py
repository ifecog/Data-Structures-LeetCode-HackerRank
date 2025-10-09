"""There is an m x n rectangular island that borders both the Pacific Ocean and Atlantic Ocean. The Pacific Ocean touches the island's left and top edges, and the Atlantic Ocean touches the island's right and bottom edges.

The island is partitioned into a grid of square cells. You are given an m x n integer matrix heights where heights[r][c] represents the height above sea level of the cell at coordinate (r, c).

The island receives a lot of rain, and the rain water can flow to neighboring cells directly north, south, east, and west if the neighboring cell's height is less than or equal to the current cell's height. Water can flow from any cell adjacent to an ocean into the ocean.

Return a 2D list of grid coordinates result where result[i] = [ri, ci] denotes that rain water can flow from cell (ri, ci) to both the Pacific and Atlantic oceans."""

from collections import defaultdict, deque

def pacificAtlantic(heights):
    if not heights or not heights[0]:
        return []
    
    m, n = len(heights), len(heights[0])
    pacific_reachable = [[False] * n for _ in range(m)]
    atlantic_reachable = [[False] * n for _ in range(m)]
    
    directions = [(0, -1), (-1, 0), (0, 1), (1, 0)]
    
    # BFS function to mark reachable cells
    def bfs(queue, reachable):
        while queue:
            x, y = queue.popleft()
            if reachable[x][y]:
                continue
            reachable[x][y] = True
            
            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                
                if 0 <= nx < m and 0 <= ny < n and not reachable[nx][ny] and heights[nx][ny] >= heights[x][y]:
                    queue.append((nx, ny))
                    
    # Pacific ocean queue (top and left)
    pacific_queue = deque()
    for i in range(m):
        pacific_queue.append((i, 0))
    for j in range(n):
        pacific_queue.append((0, j))
    bfs(pacific_queue, pacific_reachable)
    
    # Atlantic ocean queue (bottom and right)
    atlantic_queue = deque()
    for i in range(m):
        atlantic_queue.append((i, n - 1))
    for j in range(n):
        atlantic_queue.append((m - 1, j))
    bfs(atlantic_queue, atlantic_reachable)
    
    # Collect cells reachable to both oceans
    result = []
    for i in range(m):
        for j in range(n):
            if pacific_reachable[i][j] and atlantic_reachable[i][j]:
                result.append([i, j])
                
    return result


# Example usage
heights = [
  [1,2,2,3,5],
  [3,2,3,4,4],
  [2,4,5,3,1],
  [6,7,1,4,5],
  [5,1,1,2,4]
]
print(pacificAtlantic(heights))