"""You are given an m x n binary matrix grid.
In one operation, you can choose any row or column and flip each value in that row or column (i.e., changing all 0's to 1's, and all 1's to 0's).

Return true if it is possible to remove all 1's from grid using any number of operations or false otherwise."""

def removeOnes(grid):
    first_row = grid[0]
    first_row_inv = [1 - i for i in first_row]
    
    for row in grid:
        if row != first_row and row != first_row_inv:
            return False
    return True

grid = [
  [0,1,0],
  [1,0,1],
  [0,1,0]
]
print(removeOnes(grid))