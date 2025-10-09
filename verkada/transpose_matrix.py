"""Given a 2D integer array matrix, return the transpose of matrix.

The transpose of a matrix is the matrix flipped over its main diagonal, switching the matrix's row and column indices."""

def transpose(matrix):
    m, n = len(matrix), len(matrix[0])
    
    # Create a new matrix with dimensions swapped
    result = [[0] * m for _ in range(n)]
    
    # Fill transposed values
    for i in range(m):
        for j in range(n):
            result[j][i] = matrix[i][j]

    return result

matrix = [[1,2,3],[4,5,6]]
print(transpose(matrix))
# Output: [[1,4],[2,5],[3,6]]
