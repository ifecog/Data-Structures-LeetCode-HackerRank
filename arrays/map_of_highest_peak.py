"""You are given an integer matrix isWater of size m x n that represents a map of land and water cells.

If isWater[i][j] == 0, cell (i, j) is a land cell.
If isWater[i][j] == 1, cell (i, j) is a water cell.
You must assign each cell a height in a way that follows these rules:

The height of each cell must be non-negative.
If the cell is a water cell, its height must be 0.
Any two adjacent cells must have an absolute height difference of at most 1. A cell is adjacent to another cell if the former is directly north, east, south, or west of the latter (i.e., their sides are touching).
Find an assignment of heights such that the maximum height in the matrix is maximized.

Return an integer matrix height of size m x n where height[i][j] is cell (i, j)'s height. If there are multiple solutions, return any of them.
"""

from collections import deque

def highestPeak(isWater):
    if not isWater:
        return []
    
    m, n = len(isWater), len(isWater[0])
    height = [[-1] * n for _ in range(m)]
    
    queue = deque()
    for i in range(m):
        for j in range(n):
            if isWater[i][j] == 1:
                height[i][j] = 0
                queue.append((i, j))
    
    while queue:
        i, j = queue.popleft()
        for di, dj in [(0, -1), (-1, 0), (0, 1), (1, 0)]:
            ni, nj = i + di, j + dj
            if 0 <= ni < m and 0 <= nj < n and height[ni][nj] == -1:
                height[ni][nj] = height[i][j] + 1
                queue.append((ni, nj))
    
    return height