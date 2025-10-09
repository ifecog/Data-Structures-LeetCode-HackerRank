"""Given a stream of integers and a window size, calculate the moving average of all integers in the sliding window.

Implement the MovingAverage class:

MovingAverage(int size) Initializes the object with the size of the window size.
double next(int val) Returns the moving average of the last size values of the stream.
"""

from collections import deque

class MovingAverage:
    def __init__(self, size: int):
        self.size = size 
        self.queue = deque() # Queue to store the last 'size' element
        self.sum = 0
        
    def next(self, val: int):
        self.queue.append(val)
        self.sum += val
        
        # If the window exceeds the allowed size, remove oldest
        if len(self.queue) > self.size:
            removed = self.queue.popleft()
            self.sum -= removed
            
        return round(self.sum / len(self.queue), 2)
    
m = MovingAverage(3)
print(m.next(1))   # 1.0
print(m.next(10))  # (1 + 10)/2 = 5.5
print(m.next(3))   # (1 + 10 + 3)/3 = 4.67
print(m.next(5))   # (10 + 3 + 5)/3 = 6.0
print(list(m.queue))

