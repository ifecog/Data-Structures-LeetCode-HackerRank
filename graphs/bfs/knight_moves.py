"""Given a N x N chessboard, find the shortest hops needed by a Knight to reach from (x1, y1) to (x2, y2) on chessboard
"""

from collections import deque


def min_knight_moves(N, start, end):    
    (x1, y1), (x2, y2) = start, end
    if x1 == x2 and y1 == y2:
        return 0
    
    queue = deque([(x1, y1, 0)])
    visited = {(x1, y1)}
    
    while queue:
        x, y, hops = queue.popleft()
        
        for dx, dy in [
            (-1, 2), (-1, -2), (-2, -1), (-2, 1),
            (1, 2), (1, -2), (2, -1), (2, 1)
        ]:
            nx, ny = x + dx, y + dy
            if nx == x2 and ny == y2:
                return hops + 1
            
            if 0 <= nx < N and 0 <= ny < N and (nx, ny) not in visited:
                visited.add((nx, ny))
                queue.append((nx, ny, hops + 1))
    
    return -1
    

# Example usage:
N = 8 
start = (0, 0) 
end = (7, 7) 
print(min_knight_moves(N, start, end))