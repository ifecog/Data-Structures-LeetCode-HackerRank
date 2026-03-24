"""Implement a SnapshotArray that supports the following interface:

    SnapshotArray(int length) initializes an array-like data structure with the given length. Initially, each element equals 0.
    void set(index, val) sets the element at the given index to be equal to val.
    int snap() takes a snapshot of the array and returns the snap_id: the total number of times we called snap() minus 1.
    int get(index, snap_id) returns the value at the given index, at the time we took the snapshot with the given snap_id
"""

import bisect

class SnapshotArray:
    def __init__(self, length: int):
        # For each index, store a list of (snap_id, value)
        self.data = [[(0, 0)] for _ in range(length)]
        print(self.data)
        self.snap_id = 0
        
    def set(self, index: int, val: int):
        # If the last update was in the current snap_id, overwrite
        if self.data[index][-1][0] == self.snap_id:
            self.data[index][-1] = (self.snap_id, val)
        else:
            self.data[index].append((self.snap_id, val))
            
    def snap(self):
        self.snap_id += 1
        return self.snap_id - 1
    
    def get(self, index: int, snap_id: int):
        arr = self.data[index]
        
        # Find rightmost entry with snap_id <= given snap_id
        idx = bisect.bisect_right(arr, (snap_id, float('inf'))) - 1
        return arr[idx][1]
    
    
# Example usage
obj = SnapshotArray(3)   # [0,0,0]
obj.set(0, 5)            # set index 0 -> 5
id1 = obj.snap()         # snap_id = 0
obj.set(0, 6)            # set index 0 -> 6
print(obj.get(0, id1)) 
