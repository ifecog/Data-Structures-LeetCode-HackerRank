"""Given an m x n binary matrix mat, return the number of submatrices that have all ones."""

def numSubmat(mat):
    m, n = len(mat), len(mat[0])
    height = [0] * n
    result = 0
    
    for i in range(m):
        for j in range(n):
            if mat[i][j] == 0:
                height[j] = 0
            else:
                height[j] += 1
                
        for j in range(n):
            min_height = height[j]
            
            for k in range(j, -1, -1):
                if height[k] == 0:
                    break
                
                min_height = min(min_height, height[k])
                result += min_height

    return result


# Example usage
mat = [[1,0,1],[1,1,0],[1,1,0]]
print(numSubmat(mat))