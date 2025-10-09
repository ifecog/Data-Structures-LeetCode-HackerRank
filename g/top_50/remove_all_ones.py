"""You are given an m x n binary matrix grid.

In one operation, you can choose any row or column and flip each value in that row or column (i.e., changing all 0's to 1's, and all 1's to 0's).

Return true if it is possible to remove all 1's from grid using any number of operations or false otherwise."""

def removeOnes(grid):
    m, n = len(grid), len(grid[0])

    # Flip rows where the first element is 1
    for i in range(m):
        if grid[i][0] == 1:
            for j in range(n):
                grid[i][j] ^= 1
                
    # Flip columns (except the first) where the first element is 1
    for j in range(1, n):
        if grid[0][j] == 1:
            for i in range(m):
                grid[i][j] ^= 1

    # Check if all elements are 0
    for i in range(m):
        for j in range(n):
            if grid[i][j] != 0:
                return False
    
    return True

# Example usage
grid = [[0,1,0],[1,0,1],[0,1,0]]
print(removeOnes(grid))