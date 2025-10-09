from collections import defaultdict, Counter, deque, OrderedDict
import random, heapq, math, bisect
from itertools import permutations
from sortedcontainers import SortedList


class DetectSquares:
    def __init__(self):
        self.point_count = defaultdict(int) # mao to store frequency (x, y) -> count
        
    def add(self, point: list[int]):
        x, y = point
        self.point_count[(x, y)] += 1
    
    def count(self, point: list[int]):
        x, y = point
        total_squares = 0
        
        for (x2, y2), freq in self.point_count.items():
            # Must be on the same horizontal line, and not the same point
            if y2 != y or x2 == x:
                continue
            
            # Compute the side length
            d = abs(x2 - x)
            
            # Check 2 possible squares, one above and one below
            for y_offset in [d, -d]:
                p1 = (x, y + y_offset)
                p2 = (x2, y + y_offset)
                
                # Multiply the frequency of the 3 known points
                total_squares += (
                    self.point_count.get(p1, 0) *
                    self.point_count.get(p2, 0) *
                    freq
                )
        
        return total_squares
        