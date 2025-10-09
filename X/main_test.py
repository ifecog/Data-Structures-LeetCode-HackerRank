from collections import defaultdict, deque, Counter
import heapq, random, bisect
import math


def countBlackBlocks(m, n, coordinates):
    block_counts = defaultdict(int)
    result = [0] * 5
    
    for i, j in coordinates:
        for di in (0, -1):
            for dj in (0, -1):
                ni, nj = i + di, j + dj
                
                if 0 <= ni < m - 1 and 0 <= nj < n - 1:
                    block_counts[(ni, nj)] += 1
                    
    for count in block_counts.values():
        result[count] += 1
    
    total_blocks = (m - 1) * (n - 1)
    result[0] = total_blocks - sum[result[1:]]
    
    return result
