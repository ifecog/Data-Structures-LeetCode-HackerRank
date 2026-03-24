"""You are given an integer n representing the dimensions of an n x n grid, with the origin at the bottom-left corner of the grid. You are also given a 2D array of coordinates rectangles, where rectangles[i] is in the form [startx, starty, endx, endy], representing a rectangle on the grid. Each rectangle is defined as follows:

(startx, starty): The bottom-left corner of the rectangle.
(endx, endy): The top-right corner of the rectangle.
Note that the rectangles do not overlap. Your task is to determine if it is possible to make either two horizontal or two vertical cuts on the grid such that:

Each of the three resulting sections formed by the cuts contains at least one rectangle.
Every rectangle belongs to exactly one section.
Return true if such cuts can be made; otherwise, return false."""

def canMakeCuts(n, rectangles):
    def can_split(intervals):
        intervals.sort()
        
        merged = []
        for start, end in intervals:
            if not merged or merged[-1][1] <= start:
                merged.append([start, end])
            else:
                merged[-1][1] = max(merged[-1][1], end)
        
        # If we have at least 3 non overlapping blocks, we can place 2 cuts between them
        return len(merged) >= 3
    
    # Check vertical
    x_intervals = [(sx, ex) for sx, sy, ex, ey in rectangles]
    if can_split(x_intervals):
        return True
    
    y_intervals = [(sy, ey) for _, sy, _, ey in rectangles]
    if can_split(y_intervals):
        return True
    
    return False    
    
n = 5
rectangles = [[1,0,5,2],[0,2,2,4],[3,2,5,3],[0,4,4,5]]
print(canMakeCuts(n, rectangles))