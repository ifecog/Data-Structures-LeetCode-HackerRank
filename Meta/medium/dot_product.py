"""Dot Product of Two Sparse Vectors

Given two sparse vectors, compute their dot product.

Implement class SparseVector:

    SparseVector(nums) Initializes the object with the vector nums
    dotProduct(vec) Compute the dot product between the instance of SparseVector and vec

A sparse vector is a vector that has mostly zero values, you should store the sparse vector efficiently and compute the dot product between two SparseVector.

Follow up: What if only one of the vectors is sparse?

"""

class SparseVector:
    def __init__(self, nums: list[int]):
        self.data = []
        for i, v in enumerate(nums):
            if v != 0:
                self.data.append((i, v))
                
    def dotProduct(self, vec: 'SparseVector') -> int:
        i = j = 0
        A, B = self.data, vec.data
        total = 0
        
        while i < len(A) and j < len(B):
            ia, va = A[i]
            ib, vb = B[j]
            
            if ia == ib:
                total += va * vb
                i += 1
                j += 1
            elif ia < ib:
                i += 1
            else:
                j += 1
        
        return total
            


nums1 = [1,0,0,2,3]
nums2 = [0,3,0,4,0]
# Output: 8
v1 = SparseVector(nums1)
v2 = SparseVector(nums2)
print(v1.dotProduct(v2)) 
# = 1*0 + 0*3 + 0*0 + 2*4 + 3*0 = 8


# Follow up: One is sparse and the other is dense
"""For sparse + dense case:

Represent dense vector as just the original list (no compression).

Represent sparse vector as list of (index, value).

Dot product = iterate through sparse vector's indices, look up value at same index in dense list (O(1) access).

Complexity: O(k) where k = number of non-zero in sparse vector."""
class SparseVector2:
    def __init__(self, nums):
        self.data = [(i, v) for i, v in enumerate(nums) if v != 0]
        
    def dotWithDense(self, dense):
        total = 0
        
        for i, v in self.data:
            total += v * dense[i]
        
        return total
            