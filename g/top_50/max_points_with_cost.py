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
    # Naive approach:
    # dp[r][c] = points[r][c] + max(dp[r-1][c1] - abs(c1 - c) for c1 in range(n))

    # That inner max over all c1 is O(n) per cell → O(n²) per row → O(m·n²) total. Works, but too slow for large n.

    # The optimization — split the abs into two cases:

    # For a fixed c, we want max over c1 of (dp[c1] - abs(c1 - c)). Split by whether c1 is to the left or right of c:

    # If c1 <= c: dp[c1] - (c - c1) = (dp[c1] + c1) - c
    # If c1 >= c: dp[c1] - (c1 - c) = (dp[c1] - c1) + c

    # So instead of scanning all c1 for every c, precompute two running-max arrays once per row:

    # left_max[c] = best value of (dp[c1] + c1) for c1 <= c (scan left→right)
    # right_max[c] = best value of (dp[c1] - c1) for c1 >= c (scan right→left)

    # Then new_dp[c] = points[r][c] + max(left_max[c] - c, right_max[c] + c) — O(1) per cell.
    
    m, n = len(points), len(points[0])
    dp = points[0][:] # dp[c] = best score after row 0, ending at column c
    
    for r in range(1, m):
        left_max = [0] * n
        right_max = [0] * n
        
        # left_max[c] = max over c1 <= c of (dp[c1] + c1)
        left_max[0] = dp[0] + 0
        for c in range(1, n):
            left_max[c] = max(left_max[c-1], dp[c] + c)
            
        # right_max[c] = max over c1 >= c of (dp[c1] - c1)
        right_max[n-1] = dp[n-1] - (n-1)
        for c in range(n-2, -1, -1):
            right_max[c] = max(right_max[c+1], dp[c] - c)
        
        new_dp = [0] * n
        for c in range(n):
            best_prev = max(left_max[c] - c, right_max[c] + c)
            new_dp[c] = points[r][c] + best_prev
        
        dp = new_dp
    
    return max(dp)

    
# Example usage
points = [[1, 2, 3], [1, 5, 1], [3, 1, 1]]
print("Maximum Points:", maxPoints(points))