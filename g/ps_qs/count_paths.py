"""Initial Question: You are given an n×m grid and start from the bottom-left corner with the goal of reaching the bottom-right corner. The allowed moves are only to the right, diagonally up-right, and diagonally down-right. The task is to determine the total number of unique paths that can lead you from the starting point to the destination while adhering to these movement rules.

Follow-Up 1: A list of specific checkpoints within the grid is now introduced. In this variation, you are required to count only those paths that pass through each of these checkpoints once before reaching the bottom-right corner.

Follow-Up 2: The order of visiting these checkpoints is now specified. For example, if the checkpoints are labeled 1, 2, and 3, any valid path must encounter checkpoint 1 first, then checkpoint 2, and finally checkpoint 3, in that exact sequence, on its way to the destination."""

# dp[r][c] is the number of ways to reach cell (r, c)
# Transition :
# dp[r][c] = dp[r][c-1] (left) + dp[r-1][c-1] (top-left) + dp[r+1][c-1] (bottom-left)

def countPaths(m, n):
    dp = [[0] * n for _ in range(m)]
    
    # Start at the bottom left
    dp[m-1][0] = 1
    
    for c in range(1, n):
        for r in range(m):
            dp[r][c] += dp[r][c-1] # from left            
            if r > 0:
                dp[r][c] += dp[r-1][c-1]
            if r < m-1:
                dp[r][c] += dp[r+1][c-1]
    
    return dp[m-1][n-1]

print(countPaths(3, 3))  # 3x3 grid

