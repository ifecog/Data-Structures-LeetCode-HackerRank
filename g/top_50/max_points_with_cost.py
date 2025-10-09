"""You are given an m x n integer matrix points (0-indexed). Starting with 0 points, you want to maximize the number of points you can get from the matrix.

To gain points, you must pick one cell in each row. Picking the cell at coordinates (r, c) will add points[r][c] to your score.

However, you will lose points if you pick a cell too far from the cell that you picked in the previous row. For every two adjacent rows r and r + 1 (where 0 <= r < m - 1), picking cells at coordinates (r, c1) and (r + 1, c2) will subtract abs(c1 - c2) from your score.

Return the maximum number of points you can achieve.

abs(x) is defined as:

x for x >= 0.
-x for x < 0.

dp[r][c] = points[r][c] + max(dp[r - 1][k] - abs(k - c)) for all k
"""

def maxPoints(points):
    m, n = len(points), len(points[0])  # m = number of rows, n = number of columns
    
    # dp[r][c] = max score you can get ending on column c of row r
    dp = [[0] * n for _ in range(m)]
    
    # Base case: First row, just use the points directly (no penalty yet)
    for c in range(n):
        dp[0][c] = points[0][c]
    
    # Fill the dp table row by row
    for r in range(1, m):
        # prefix_max[c] will store the best (dp[r-1][k] + k) for k <= c
        prefix_max = [0] * n
        prefix_max[0] = dp[r - 1][0] + 0
        for c in range(1, n):
            prefix_max[c] = max(prefix_max[c - 1], dp[r - 1][c] + c)
        
        # suffix_max[c] will store the best (dp[r-1][k] - k) for k >= c
        suffix_max = [0] * n
        suffix_max[-1] = dp[r - 1][-1] - (n - 1)
        for c in range(n - 2, -1, -1):
            suffix_max[c] = max(suffix_max[c + 1], dp[r - 1][c] - c)

        # Calculate dp[r][c] using the best possible transitions
        for c in range(n):
            # max of coming from left (prefix) or right (suffix)
            dp[r][c] = points[r][c] + max(prefix_max[c] - c, suffix_max[c] + c)

    # The answer is the max value in the last row
    return max(dp[-1])

    
# Example usage
points = [[1, 2, 3], [1, 5, 1], [3, 1, 1]]
print("Maximum Points:", maxPoints(points))