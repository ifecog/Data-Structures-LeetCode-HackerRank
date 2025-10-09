"""Design and implement an iterator to flatten a 2d vector. It should support the following operations: next and hasNext."""

class Vector2D:
    def __init__(self, vec):
        self.vec = vec
        self.row = 0
        self.col = 0
        
    def hasNext(self):
        while self.row < len(self.vec) and self.col >= len(self.vec[self.row]):
            self.row += 1
            self.col = 0
            
        return self.row < len(self.vec)
    
    def next(self):
        if not self.hasNext:
            raise StopIteration('No more elements')
        
        result = self.vec[self.row][self.col]
        self.col += 1
        
        return result
    
v = Vector2D([[1, 2], [3], [], [4, 5]])
result = []
while v.hasNext():
    result.append(v.next())

print(result)  # Output: [1, 2, 3, 4, 5]
