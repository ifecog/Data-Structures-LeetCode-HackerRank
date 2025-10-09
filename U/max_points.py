"""You are given an m x n integer matrix grid and an array queries of size k.

Find an array answer of size k such that for each integer queries[i] you start in the top left cell of the matrix and repeat the following process:

    If queries[i] is strictly greater than the value of the current cell that you are in, then you get one point if it is your first time visiting this cell, and you can move to any adjacent cell in all 4 directions: up, down, left, and right.
    Otherwise, you do not get any points, and you end this process.

After the process, answer[i] is the maximum number of points you can get. Note that for each query you are allowed to visit the same cell multiple times.

Return the resulting array answer."""

import heapq

def maxPoints(grid, queries):
    m, n = len(grid), len(grid[0])
    k = len(queries)
    answer = [0] * k
    
    # Create a list of queries with their original indices to sort and process them
    sorted_queries = sorted((val, idx) for idx, val in enumerate(queries))
    
    directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]
    
    # Min-heap to process cells in increasing order of their values
    heap = []
    heapq.heappush(heap, (grid[0][0], 0, 0))
    visited = [[False] * n for _ in range(m)]
    visited[0][0] = True
    count = 0
    
    for val, idx in sorted_queries:
        while heap and heap[0][0] < val:
            current_val, i, j = heapq.heappop(heap)
            count += 1
            
            for di, dj in directions:
                ni, nj = i + di, j + dj
                
                if 0 <= ni < m and 0 <= nj < n and not visited[ni][nj]:
                    visited[ni][nj] = True
                    heapq.heappush(heap, (grid[ni][nj], ni, nj))
        
        answer[idx] = count
    
    return answer


# Example usage
grid = [[1,2,3],[2,5,7],[3,5,1]]
queries = [5,6,2]
print(maxPoints(grid, queries))