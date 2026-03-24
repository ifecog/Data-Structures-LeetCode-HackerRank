"""There is an m x n rectangular island that borders both the Pacific Ocean and Atlantic Ocean. The Pacific Ocean touches the island's left and top edges, and the Atlantic Ocean touches the island's right and bottom edges.

The island is partitioned into a grid of square cells. You are given an m x n integer matrix heights where heights[r][c] represents the height above sea level of the cell at coordinate (r, c).

The island receives a lot of rain, and the rain water can flow to neighboring cells directly north, south, east, and west if the neighboring cell's height is less than or equal to the current cell's height. Water can flow from any cell adjacent to an ocean into the ocean.

Return a 2D list of grid coordinates result where result[i] = [ri, ci] denotes that rain water can flow from cell (ri, ci) to both the Pacific and Atlantic oceans."""

def pacificAtlantic(heights):
    if not heights or not heights[0]:
        return []
    
    m, n = len(heights), len(heights[0])
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    
    # Initialize visited matrices for both oceans
    pacific_visited = [[False] * n for _ in range(m)]
    atlantic_visited = [[False] * n for _ in range(m)]
    
    def dfs(row, col, visited):
        """DFS to mark all cells reachable from current cell"""
        visited[row][col] = True
        
        for dr, dc in directions:
            new_row, new_col = row + dr, col + dc
            
            if 0 <= new_row < m and 0 <= new_col < n:
                # Check if not visited and water can flow (heights[new] <= heights[current])
                if not visited[new_row][new_col] and heights[new_row][new_col] >= heights[row][col]:
                    dfs(new_row, new_col, visited) 
    
    # Start DFS from Pacific borders (left and top)
    for i in range(m):
        dfs(i, 0, pacific_visited)  # Left border
    for j in range(n):
        dfs(0, j, pacific_visited)  # Top border
    
    # Start DFS from Atlantic borders (right and bottom)
    for i in range(m):
        dfs(i, n - 1, atlantic_visited)  # Right border
    for j in range(n):
        dfs(m - 1, j, atlantic_visited)  # Bottom border
    
    # Find cells reachable from both oceans
    result = []
    for i in range(m):
        for j in range(n):
            if pacific_visited[i][j] and atlantic_visited[i][j]:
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