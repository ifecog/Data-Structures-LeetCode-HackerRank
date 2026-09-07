"""Given an m x n binary matrix filled with 0's and 1's, find the largest square containing only 1's and return its area."""
"""A farmer wants to farm their land with the maximum area where good land is present. The land is represented as a matrix with 1s and 0s. 1s mean good land and 0s means bad land. The farmer wants to  farm in a square of good land with the maximum area. Please, help the farmer to find the maximum area of the land they can farm in good land."""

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
    dp = [[0] * (n) for _ in range(m)]
    max_side = 0
    
    for i in range(m):
        for j in range(n):
            if matrix[i][j] == "1":
                if i == 0 and j == 0:
                    dp[i][j] = 1
                else:
                    dp[i][j] = 1 + min(
                        dp[i-1][j],
                        dp[i][j-1],
                        dp[i-1][j-1]
                    )
                max_side = max(max_side, dp[i][j])
    
    return max_side**2


matrix = [["1","0","1","0","0"],["1","0","1","1","1"],["1","1","1","1","1"],["1","0","0","1","0"]]
print(maximalSquare(matrix))