"""
Given a matrix of size n*m with tower heights as input. For each tower you are allowed to jump to other neighbour tower if height of current tower < height of neighbour tower. Find the maximum number of towers you can jump.
"""

def maxJumps(matrix):
    if not matrix or not matrix[0]:
        return 0
    
    n, m = len(matrix), len(matrix[0])
    
    # Directions: up, down, left, right
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    # Memoization dictionary to store computed results for each position
    memo = {}
    
    def dfs(i, j):
        """
        Perform DFS to find the maximum jumps starting from position (i, j)
        
        Args:
            i, j: Current position coordinates
            
        Returns:
            Maximum jumps starting from (i, j)
        """
        # If result is already computed, return it
        if (i, j) in memo:
            return memo[(i, j)]
        
        max_jumps = 0  # We count jumps, not towers
        
        # Check all four neighbors
        for di, dj in directions:
            ni, nj = i + di, j + dj
            
            # Check if neighbor is within bounds and if we can jump to neighbor (neighbor height > current height)
            if 0 <= ni < n and 0 <= nj < m and matrix[ni][nj] > matrix[i][j]:
                # Recursively find jumps from neighbor and add 1 for current jump
                jumps_from_neighbor = dfs(ni, nj)
                max_jumps = max(max_jumps, jumps_from_neighbor + 1)
        
        memo[(i, j)] = max_jumps
        return max_jumps
    
    # Try starting from every tower and find the maximum
    result = 0
    for i in range(n):
        for j in range(m):
            result = max(result, dfs(i, j))
    
    return result

def maxTowers(matrix):
    jumps = maxJumps(matrix)
    return jumps + 1 if jumps > 0 else 1


# Example usage
matrix = [
    [60, 60, 40],
    [50, 40, 45],
    [15, 10, 10]
]
print(maxJumps(matrix))
print(maxTowers(matrix))