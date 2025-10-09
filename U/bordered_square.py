"""Given a 2D grid of 0s and 1s, return the number of elements in the largest square subgrid that has all 1s on its border, or 0 if such a subgrid doesn't exist in the grid.

 """
 
def largest1BorderedSquare(grid):
    m, n = len(grid), len(grid[0])
    
    # Precompute consecutive 1s to the right and down
    right = [[0] * n for _ in range(m)]
    down = [[0] * n for _ in range(m)]
    
    # Fill from bottom-right to top-left
    for i in range(m - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            if grid[i][j] == 1:
                # Consecutive 1s to the right
                right[i][j] = 1 + (right[i][j+1] if j+1 < n else 0)
                # Consecutive 1s downward
                down[i][j] = 1 + (down[i+1][j] if i+1 < m else 0)
                
    max_side = 0   # length of the largest valid square
    
    # Try each cell (i,j) as the top-left corner of a square
    for i in range(m):
        for j in range(n):
            # max possible side length from (i,j)
            side = min(right[i][j], down[i][j])
            
            # shrink candidate side until it is <= max_side
            while side > max_side:
                # bottom border check: (i+side-1, j) has >= side 1s to the right
                # right border check: (i, j+side-1) has >= side 1s downward
                if right[i + side - 1][j] >= side and down[i][j + side - 1] >= side:
                    max_side = side   # found a valid larger square
                side -= 1
    
    # Return area of the largest valid square
    return max_side ** 2

grid = [
    [1, 1, 1],
    [1, 0, 1],
    [1, 1, 1]
]
print(largest1BorderedSquare(grid))

 
 
 
def countMatchingSubarrays(nums, pattern):
    n = len(nums)
    m = len(pattern)
    count = 0

    for i in range(n - m):
        match = True
        
        for k in range(m):
            diff = nums[i + k + 1] - nums[i + k]
            
            # Translate difference into pattern match: 1, 0, -1
            if pattern[k] == 1 and diff <= 0:
                match = False
                break
            elif pattern[k] == 0 and diff != 0:
                match = False
                break
            elif pattern[k] == -1 and diff >= 0:
                match = False
                break
            
        if match:
            count += 1
     
    return count