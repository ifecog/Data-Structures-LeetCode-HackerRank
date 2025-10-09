"""
Given an m x n integers matrix, return the length of the longest increasing path in matrix.

From each cell, you can either move in four directions: left, right, up, or down. You may not move diagonally or move outside the boundary (i.e., wrap-around is not allowed)."""

def longestIncreasingPath(matrix):
    if not matrix or not matrix[0]:
        return 0
    
    m, n = len(matrix), len(matrix[0])
    
    # Memoization table to store computed results
    memo = {}
    
    # Directions: up, down, left, right
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    def dfs(i, j):
        """
        DFS with memoization to find longest path starting from (i, j)
        """
        # If already computed, return cached result
        if (i, j) in memo:
            return memo[(i, j)]
        
        # Base case: single cell path has length 1
        max_length = 1
        
        # Try all four directions
        for di, dj in directions:
            ni, nj = i + di, j + dj
            
            # Check bounds and increasing condition
            if (0 <= ni < m and 0 <= nj < n and 
                matrix[ni][nj] > matrix[i][j]):
                
                # Recursively find longest path from neighbor
                max_length = max(max_length, 1 + dfs(ni, nj))
        
        # Cache the result
        memo[(i, j)] = max_length
        return max_length
    
    # Try starting from each cell and find global maximum
    result = 0
    for i in range(m):
        for j in range(n):
            result = max(result, dfs(i, j))
    
    return result

# Example usage
matrix = [[9,9,4],[6,6,8],[2,1,1]]
print(longestIncreasingPath(matrix))