from collections import defaultdict, deque, Counter, OrderedDict
from sortedcontainers import SortedList
import random
import bisect
import heapq
import random
import itertools
import math
import threading
from enum import Enum


def updateMatrix(mat):
    if not mat or not mat[0]:
        return 0
    
    m, n = len(mat), len(mat[0])
    distance = [[float('inf')] * n for _ in range(m)]
    
    queue = deque()
    for i in range(m):
        for j in range(n):
            if mat[i][j] == 0:
                distance[i][j] = 0
                queue.append((i, j))
    
    directions = [(0, -1), (-1, 0), (0, 1), (1, 0)]
    while queue:
        i, j = queue.popleft()
        
        for di, dj in directions:
            ni, nj = i + di, j + dj
            
            if 0 <= ni < m and 0 <= nj < n and distance[ni][nj] > distance[i][j] + 1:
                distance[ni][nj] = distance[i][j] + 1
                queue.append((ni, nj))
    
    return distance

mat = [[0,0,0],[0,1,0],[1,1,1]]
print(updateMatrix(mat))