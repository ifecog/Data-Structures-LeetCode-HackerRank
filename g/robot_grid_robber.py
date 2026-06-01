"""You are given an m x n grid. A robot starts at the top-left corner of the grid (0, 0) and wants to reach the bottom-right corner (m - 1, n - 1). The robot can move either right or down at any point in time.

The grid contains a value coins[i][j] in each cell:

If coins[i][j] >= 0, the robot gains that many coins.
If coins[i][j] < 0, the robot encounters a robber, and the robber steals the absolute value of coins[i][j] coins.
The robot has a special ability to neutralize robbers in at most 2 cells on its path, preventing them from stealing coins in those cells.

Note: The robot's total coins can be negative.

Return the maximum profit the robot can gain on the route."""

# state: dp[i][j][k] is the max profit the robot can gain at point (i, j) after using k neutralizations
# Can be 0, 1, 0r 2 neutralizations

def maximumAmount(coins):
    m, n = len(coins), len(coins[0])
    NEG_INF = float('-inf')

    dp = [[[NEG_INF]*3 for _ in range(n)] for _ in range(m)]

    # base case
    dp[0][0][0] = coins[0][0]
    if coins[0][0] < 0:
        dp[0][0][1] = 0

    for i in range(m):
        for j in range(n):
            if i == 0 and j == 0:
                continue

            for k in range(3):
                best_prev = NEG_INF

                if i > 0:
                    best_prev = max(best_prev, dp[i-1][j][k])
                if j > 0:
                    best_prev = max(best_prev, dp[i][j-1][k])

                # take value normally
                if best_prev != NEG_INF:
                    dp[i][j][k] = max(dp[i][j][k], best_prev + coins[i][j])

                # neutralize robber
                if coins[i][j] < 0 and k > 0:
                    best_prev = NEG_INF
                    if i > 0:
                        best_prev = max(best_prev, dp[i-1][j][k-1])
                    if j > 0:
                        best_prev = max(best_prev, dp[i][j-1][k-1])

                    if best_prev != NEG_INF:
                        dp[i][j][k] = max(dp[i][j][k], best_prev)

    return max(dp[m-1][n-1])
                

coins = [[0,1,-1],[1,-2,3],[2,-3,4]]
print(maximumAmount(coins))