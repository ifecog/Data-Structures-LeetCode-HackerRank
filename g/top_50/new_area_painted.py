"""There is a long and thin painting that can be represented by a number line. You are given a 0-indexed 2D integer array paint of length n, where paint[i] = [starti, endi]. This means that on the ith day you need to paint the area between starti and endi.

Painting the same area multiple times will create an uneven painting so you only want to paint each area of the painting at most once.

Return an integer array worklog of length n, where worklog[i] is the amount of new area that you painted on the ith day.
"""

def amountUnpainted(paint):
    next_unpainted = {} # next_unpainted[x] tells us the nest unpainted position >= x
    
    def find(x):
        # Path compression to jump to the next unpainted spot
        if x not in next_unpainted:
            return x
        next_unpainted[x] = find(next_unpainted[x])
        return next_unpainted[x]
    
    worklog = []
    
    for start, end in paint:
        painted_today = 0
        pos = find(start)
        
        while pos < end:
            painted_today += 1
            
            # Mark pos as painted and jump to the next position
            next_unpainted[pos] = pos + 1
            pos = find(pos)
            
        worklog.append(painted_today)
        
    return worklog


paint = [[1,4], [2,6], [8,10], [3,4]]
print(amountUnpainted(paint))