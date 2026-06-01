"""
Given an m x n integers matrix, return the length of the longest increasing path in matrix.

From each cell, you can either move in four directions: left, right, up, or down. You may not move diagonally or move outside the boundary (i.e., wrap-around is not allowed)."""

def longestIncreasingPath(matrix):
    if not matrix or not matrix[0]:
        return 0
    
    m, n = len(matrix), len(matrix[0])
    
    # Memoization table to store computed results
    memo = {}
    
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
        for di, dj in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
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
    return max(dfs(r, c) for r in range(m) for c in range(n))


# Example usage
matrix = [[9,9,4],[6,6,8],[2,1,1]]
print(longestIncreasingPath(matrix))


def longestIncreasingPathWithK(matrix, k):
    if not matrix or not matrix[0]:
        return 0
    
    m, n = len(matrix), len(matrix[0])
    # New Memo state: (row, col, k_remaining)
    memo = {}

    def dfs(i, j, k_rem):
        if (i, j, k_rem) in memo:
            return memo[(i, j, k_rem)]

        max_len = 1
        
        for di, dj in [(0, -1), (-1, 0), (0, 1), (1, 0)]:
            ni, nj = i + di, j + dj
            
            if 0 <= ni < m and 0 <= nj < n:
                # Option 1: Standard move
                if matrix[ni][nj] > matrix[i][j]:
                    max_len = max(max_len, 1 + dfs(ni, nj, k_rem))
                
                # Option b, repaint
                elif k_rem > 0:
                    max_len = max(max_len, 1 + dfs(ni, nj, k_rem - 1))
        
        memo[(i, j, k_rem)] = max_len
        return max_len
    
    return max(dfs(i, j, k) for i in range(m) for j in range(n))


# Standard "Longest Increasing Path" would return 3 (1 -> 2 -> 3)
# because it can't move from 3 to 0.
matrix = [
    [1, 2, 3],
    [0, 0, 0],
    [7, 8, 9]
]

# With K = 1, we can "repaint" one of the 0s to be a 4.
# New path: 1 -> 2 -> 3 -> (4) -> 8 -> 9 (Length: 6)
k = 1

print(f"Longest path with {k} repaints: {longestIncreasingPathWithK(matrix, k)}")
# Output: 6
