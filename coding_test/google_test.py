from collections import defaultdict, Counter, deque, OrderedDict
import random, math
from itertools import permutations
from typing import Optional
from functools import lru_cache
import math
import threading
from heapq import heapify, heappop, heappush 
from bisect import bisect_left, bisect_right
import unittest

MOD = 10**9 + 7


def largestIsland(grid):
    if not grid or not grid[0]:
        return 0
    
    n = len(grid)
    label = 2
    island_sizes = defaultdict(int) # label -> size
    directions = [(0, -1), (-1, 0), (0, 1), (1, 0)]
    
    def dfs(i, j, current_label):
        if not (0 <= i < n and 0 <= j < n) or grid[i][j] != 1:
            return 0
        grid[i][j] = current_label
        
        area = 1
        for di, dj in directions:
            area += dfs(i+di, j+dj, current_label)
        return area
    
    for i in range(n):
        for j in range(n):
            if grid[i][j] == 1:
                area = dfs(i, j, label)
                island_sizes[label] = area
                label += 1
    
    max_area = max(island_sizes.values(), default=0)
    
    for i in range(n):
        for j in range(n):
            if grid[i][j] == 0:
                current_area = 1
                visited_islands = set()
                
                for di, dj in directions:
                    ni, nj = i + di, j + dj
                    if 0 <= ni < n and 0 <= nj < n:
                        neighbor_label =  grid[ni][nj]
                        
                        if neighbor_label > 1 and neighbor_label not in visited_islands:
                            visited_islands.add(neighbor_label)
                            current_area += island_sizes[neighbor_label]
                
                max_area = max(max_area, current_area)
    
    return max_area if max_area != -1 else n * n


# Example usage
grid = [[1,0],[0,1]]
print(largestIsland(grid))


"""
    You are given an n x n binary matrix grid where 1 represents land and 0 represents water.

    An island is a 4-directionally connected group of 1's not connected to any other 1's. There are exactly two islands in grid.

    You may change 0's to 1's to connect the two islands to form one island.

    Return the smallest number of 0's you must flip to connect the two islands.
"""


def shortestBridge(grid):
    if not grid or not grid[0]:
        return -1
    
    n = len(grid)
    directions = [(0, -1), (-1, 0), (0, 1), (1, 0)]
    label = 2
    
    def dfs(i, j, current_label):
        if not (0 <= i < n and 0 <= j < n) or grid[i][j] != 1:
            return
        grid[i][j] = current_label
        
        for di, dj in directions:
            dfs(i+di, j+dj, current_label)
    
    # Mark island cells
    for i in range(n):
        for j in range(n):
            if grid[i][j] == 1:
                dfs(i, j, label)
                label += 1
    
    queue = deque()
    for i in range(n):
        for j in range(n):
            if grid[i][j] == 2:
                queue.append((i, j, 0))
                
    visited = {(i, j)}

    while queue:
        i, j, flips = queue.popleft()
        
        for di, dj in directions:
            ni, nj = i + di, j + dj
            if 0 <= ni < n and 0 <= nj < n:
                if grid[ni][nj] == 3:
                    return flips
                if grid[ni][nj] == 0:
                    grid[ni][nj] = 2
                    visited.add((ni, nj))
                    queue.append((ni, nj, flips + 1))
    
    return -1

grid = [
    [1, 1, 0, 0, 0],
    [1, 0, 0, 0, 1],
    [0, 0, 0, 1, 1],
    [0, 0, 0, 0, 0],
]

print(shortestBridge(grid))