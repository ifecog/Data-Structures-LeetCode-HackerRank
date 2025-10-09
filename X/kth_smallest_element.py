"""Given an n x n matrix where each of the rows and columns is sorted in ascending order, return the kth smallest element in the matrix.

Note that it is the kth smallest element in the sorted order, not the kth distinct element.

You must find a solution with a memory complexity better than O(n2)."""

def kthSmallest(matrix, k):
    n = len(matrix)
    
    def countLessEqual(mid):
        # Count of elements <= mid
        count = 0
        row = n - 1
        col = 0
        
        while row >= 0 and col < n:
            if matrix[row][col] <= mid:
                count += row + 1
                col += 1
            else:
                row -= 1
        
        return count
    
    left, right = matrix[0][0], matrix[-1][-1]
    while left < right:
        mid = (left + right) // 2
        
        if k > countLessEqual(mid):
            left = mid + 1
        else:
            right = mid
    
    return left


# Example usage
matrix = [[1,5,9],[10,11,13],[12,13,15]]
k = 8
print(kthSmallest(matrix, k))