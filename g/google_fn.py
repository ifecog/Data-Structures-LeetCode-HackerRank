"""Question: Write a function `fn(value: int)` that takes an integer as input and stores it in a data stream. After each insertion, it must return a tuple from the data stream satisfying: `abs(x-y) <= distance && abs(y-z) <= distance && abs(z-x) <= distance`. If no such tuple exists, return `None`."""

# This is equivalent to saying that:
# max(x, y, z) - min(x, y, z) <= distance

import bisect

class StreamTripletOptimized:
    def __init__(self, distance):
        self.distance = distance
        self.arr = []
        self.found = None
    
    def fn(self, value: int):
        if self.found:
            return self.found
        
        # insert in sorted order
        pos = bisect.bisect_left(self.arr, value)
        self.arr.insert(pos, value)
        
        # possible windows that may contain the new value
        start = max(0, pos - 2)
        end = min(len(self.arr) - 3, pos)
        
        for i in range(start, end + 1):
            if self.arr[i+2] - self.arr[i] <= self.distance:
                self.found = (self.arr[i], self.arr[i+1], self.arr[i+2])
                return self.found
        
        return None


class StreamTriplet:
    def __init__(self, distance):
        self.distance = distance
        self.arr = []
    
    def fn(self, value: int) -> tuple[int] | None:
        bisect.insort(self.arr, value)
        
        for i in range(len(self.arr) - 2):
            if self.arr[i+2] - self.arr[i] <= self.distance:
                return (self.arr[i], self.arr[i+1], self.arr[i+2])

        return None
    

stream = StreamTripletOptimized(distance=3)

print(stream.fn(1))   # None
print(stream.fn(10))  # None
print(stream.fn(3))   # None
print(stream.fn(2))   # (1,2,3)
print(stream.fn(8))   # (1,2,3)