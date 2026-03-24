"""
On an n x n chessboard, a knight starts at the cell (row, column) and attempts to make exactly k moves. The rows and columns are 0-indexed, so the top-left cell is (0, 0), and the bottom-right cell is (n - 1, n - 1).

A chess knight has eight possible moves it can make, as illustrated below. Each move is two cells in a cardinal direction, then one cell in an orthogonal direction.


Each time the knight is to move, it chooses one of eight possible moves uniformly at random (even if the piece would go off the chessboard) and moves there.

The knight continues moving until it has made exactly k moves or has moved off the chessboard.

Return the probability that the knight remains on the board after it has stopped moving
"""
# dp[step][i][j] is the probability that the knight is at cell (i, j) after exactly `steps` move 

def knightProbability(n, k, row, col):
    moves = [
        (-1, 2), (-1, -2), (1, -2), (1, 2),
        (-2, -1), (-2, 1), (2, -1), (2, 1)
    ]
    
    # dp[i][j] = probability knight is at (i, j) after current step
    dp = [[0] * n for _ in range(n)]
    dp[row][col] = 1.0 # starting position
    
    # Perform k moves
    for step in range(k):
        new_dp = [[0] * n for _ in range(n)]
        
        for i in range(n):
            for j in range(n):
                if dp[i][j] > 0:
                    # Distribute probability to next valid positions
                    for di, dj in moves:
                        ni, nj = i + di, j + dj
                        if 0 <= ni < n and 0 <= nj < n:
                            new_dp[ni][nj] += dp[i][j] / 8
        
        dp = new_dp
        
    return sum(sum(row) for row in dp)