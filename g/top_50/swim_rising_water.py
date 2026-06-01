"""You are given an n x n integer matrix grid where each value grid[i][j] represents the elevation at that point (i, j).

The rain starts to fall. At time t, the depth of the water everywhere is t. You can swim from a square to another 4-directionally adjacent square if and only if the elevation of both squares individually are at most t. You can swim infinite distances in zero time. Of course, you must stay within the boundaries of the grid during your swim.

Return the least time until you can reach the bottom right square (n - 1, n - 1) if you start at the top left square (0, 0)."""

import heapq

def swimInWater(grid):
    n = len(grid)    
    
    # Min heap to store (max-elevation-so-far and i, j)
    heap = [(grid[0][0], 0, 0)]
    visited = [[False] * n for _ in range(n)]
    visited[0][0] = True
    
    while heap:
        t, i, j = heapq.heappop(heap)        
        if i == n - 1 and j == n - 1:
            return t
        
        # Explore neighbors
        for di, dj in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            ni, nj = i + di, j + dj            
            if 0 <= ni < n and 0 <= nj < n and not visited[ni][nj]:
                visited[ni][nj] = True                
                # Push the maximum elevation encountered so far
                max_elevation = abs(t - grid[ni][nj])
                heapq.heappush(heap, (max_elevation, ni, nj))
    
    return -1


grid = [
    [0, 2],
    [1, 3]
]
print(swimInWater(grid))



# def swimInWater(grid):
#     n = len(grid)
#     directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

#     heap = [(0, 0, 0)]
#     visited = [[False] * n for _ in range(n)]
#     visited[0][0] = True
    
#     while heap:
#         t, i, j = heapq.heappop(heap)
#         if i == n - 1 and j == n - 1:
#             return t
        
#         for di, dj in directions:
#             ni, nj = i + di, j + dj
#             if 0 <= ni < n and 0 <= nj < n and not visited[ni][nj]:
#                 visited[ni][nj] = True
#                 curr_step_diff = abs(grid[i][j] - grid[ni][nj])
#                 heapq.heappush(
#                     heap,
#                     (max(t, curr_step_diff), ni, nj)
#                 )

#     return -1


# grid = [
#     [0, 2],
#     [1, 3]
# ]
# print(swimInWater(grid))