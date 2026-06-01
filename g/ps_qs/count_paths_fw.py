"""Follow-Up 1: A list of specific checkpoints within the grid is now introduced. In this variation, you are required to count only those paths that pass through each of these checkpoints once before reaching the bottom-right corner."""
def countPathsBetween(m, start_r, start_c, end_r, end_c):
    if start_r == end_r and start_c == end_c:
        return 1
    
    if start_c > end_c:
        return 0 # can't move left
    
    cols = end_c - start_c + 1
    dp = [[0] * cols for _ in range(m)]
    dp[start_r][0] = 1
    
    for c in range(1, cols):
        for r in range(m):
            dp[r][c] += dp[r][c-1]
            if r > 0:
                dp[r][c] += dp[r-1][c-1]
            if r < m-1:
                dp[r][c] += dp[r+1][c-1]
    
    return dp[end_r][cols-1]


def countPathsWithCheckPoints(m, n, checkPoints):
    # Sort checkpoints by column
    checkPoints.sort(key=lambda i: i[1])
    
    start, end = (m-1, 0), (m-1, n-1)
    waypoints = [start] + checkPoints + [end]
    
    total = 1
    for i in range(len(waypoints) - 1):
        r1, c1 = waypoints[i]
        r2, c2 = waypoints[i + 1]
        
        segment = countPathsBetween(m, r1, c1, r2, c2)
        if segment == 0:
            return 0
        total *= segment
    
    return total

# Example usage
m = 3
n = 5
checkPoints = [[1, 1], [1, 3]] # must pass through (row1,col1) and (row0,col2)

result = countPathsWithCheckPoints(m, n, checkPoints)
print(f"Number of valid paths: {result}")