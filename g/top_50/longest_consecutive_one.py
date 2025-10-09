"""Given a 01 matrix M, find the longest line of consecutive one in the matrix. The line could be horizontal, vertical, diagonal or anti-diagonal. """

# We define a dp table: dp[i][j][dir]

def longestLine(M):
    if not M or not M[0]:
        return 0
    
    m, n = len(M), len(M[0])
    
    # 3D dp array: m * n * 4
    # 4 directions: 0 -> horizontal; 1 -> vertical; 2 -> diagonal; 3 -> anti-diagonal
    dp = [[[0] * 4 for _ in range(n)] for _ in range(m)]
    
    max_len = 0
    
    for i in range(m):
        for j in range(n):
            if M[i][j] == 1:
                # Horizontal
                dp[i][j][0] = 1 + (dp[i][j-1][0] if j > 0 else 0)
                
                # Vertical
                dp[i][j][1] = 1 + (dp[i-1][j][1] if i > 0 else 0)
                
                # Diagonal
                dp[i][j][2] = 1 + (dp[i-1][j-1][2] if i > 0 and j > 0 else 0)
                
                # Anti-diagonal
                dp[i][j][3] = 1 + (dp[i-1][j+1][3] if i > 0 and j < n - 1 else 0)
                
                max_len = max(max_len, max(dp[i][j]))
                
    return max_len


# Example usage
M = [
    [0,1,1,0],
    [0,1,1,0],
    [0,0,0,1]
]

print(longestLine(M))  # Output: 3
