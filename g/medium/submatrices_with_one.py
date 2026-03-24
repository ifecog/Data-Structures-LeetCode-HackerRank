"""Given an m x n binary matrix mat, return the number of submatrices that have all ones.
"""

def numSubmat(mat):
    # Edge case: empty matrix
    if not mat or not mat[0]:
        return 0
    
    m, n = len(mat), len(mat[0])

    # height[j] = number of consecutive 1s ending at current row in column j
    height = [0] * n

    # Result: total number of all-ones submatrices
    res = 0
    
    # Iterate over each row (treat each row as the bottom of submatrices)
    for i in range(m):

        # Build / update the histogram for this row
        for j in range(n):
            if mat[i][j] == 0:
                # Reset height if we hit a zero
                height[j] = 0
            else:
                # Increase height for consecutive ones
                height[j] += 1
        
        # For each column, treat it as the RIGHT boundary of submatrices
        for j in range(n):

            # Minimum height of the current submatrix window
            min_height = height[j]
            
            # Expand leftwards from column j
            for k in range(j, -1, -1):

                # If a zero-height column is hit, no more valid submatrices
                if height[k] == 0:
                    break

                # Height of rectangle is limited by the shortest column so far
                min_height = min(min_height, height[k])

                # Add number of submatrices with:
                # - bottom at row i
                # - right boundary at j
                # - left boundary between k and j
                res += min_height
    
    return res


mat = [[1,0,1],[1,1,0],[1,1,0]]
print(numSubmat(mat))