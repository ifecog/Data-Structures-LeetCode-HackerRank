"""You are given a stream of points on the X-Y plane. Design an algorithm that:

Adds new points from the stream into a data structure. Duplicate points are allowed and should be treated as different points.
Given a query point, counts the number of ways to choose three points from the data structure such that the three points and the query point form an axis-aligned square with positive area.
An axis-aligned square is a square whose edges are all the same length and are either parallel or perpendicular to the x-axis and y-axis.

Implement the DetectSquares class:

DetectSquares() Initializes the object with an empty data structure.
void add(int[] point) Adds a new point point = [x, y] to the data structure.
int count(int[] point) Counts the number of ways to form axis-aligned squares with point point = [x, y] as described above."""

from collections import defaultdict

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
                # Other 2 points
                p1 = (x, y + y_offset)
                p2 = (x2, y + y_offset)
                
                # Multiply the frequency of the 3 known points
                total_squares += (
                    self.point_count.get(p1, 0) *
                    self.point_count.get(p2, 0) *
                    freq
                )
        
        return total_squares
        

# Example usage
ds = DetectSquares()
ds.add([3, 10])
ds.add([11, 2])
ds.add([3, 2])
print(ds.count([11, 10]))  # ➝ Should return 1 (square: (11,10), (11,2), (3,10), (3,2))
