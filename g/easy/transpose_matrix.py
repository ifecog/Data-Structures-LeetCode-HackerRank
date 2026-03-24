"""Given a 2D integer array matrix, return the transpose of matrix.

The transpose of a matrix is the matrix flipped over its main diagonal, switching the matrix's row and column indices."""

def transpose(matrix):
    m, n = len(matrix), len(matrix[0])
    res = [[0] * m for _ in range(n)]
    
    for i in range(m):
        for j in range(n):
            res[j][i] = matrix[i][j]
    
    return res