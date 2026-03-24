"""Given an m x n binary matrix filled with 0's and 1's, find the largest square containing only 1's and return its area."""

# dp[i][j] is the side length of the largest square of 1s whose bottom-right corner is at (i, j)

# Transition rule
# if matrix[i][j] == 1:
#     dp[i][j] = 1 + min(
#         dp[i-1][j],
#         dp[i][j-1],
#         dp[i-1][j-1]
#     )
# This is because a square can only grow if all three neighbors support it

def maximalSquare(matrix):
    if not matrix or not matrix[0]:
        return 0
    
    m, n = len(matrix), len(matrix[0])
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    max_side = 0
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if matrix[i - 1][j - 1] == '1':
                dp[i][j] = 1 + min(
                    dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1]
                )
                max_side = max(max_side, dp[i][j])
    
    return max_side