"""Given a m * n matrix of ones and zeros, return how many square submatrices have all ones."""

# dp[i][j] is the side length of the largest square submatrix whose bottom right-corner is at cell(i, j)
# For any cell (i, j) in the first row and column, the largest square ending there can only have a side length of 1

def countSquares(matrix: list[list[int]]) -> int:
    if not matrix or not matrix[0]:
        return 0
    
    m, n = len(matrix), len(matrix[0])
    dp = [[0] * n for _ in range(m)]
    total_squares = 0
    
    for i in range(m):
        for j in range(n):
            if matrix[i][j] == 1:
                if i == 0 or j == 0:
                    dp[i][j] = 1
                else:
                    dp[i][j] = min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]) + 1
                total_squares += dp[i][j]
                
    return total_squares

matrix = [
  [0,1,1,1],
  [1,1,1,1],
  [0,1,1,1]
]
print(countSquares(matrix))