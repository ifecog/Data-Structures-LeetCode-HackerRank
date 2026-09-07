"""You are given a list of bombs. The range of a bomb is defined as the area where its effect can be felt. This area is in the shape of a circle with the center as the location of the bomb.

The bombs are represented by a 0-indexed 2D integer array bombs where bombs[i] = [xi, yi, ri]. xi and yi denote the X-coordinate and Y-coordinate of the location of the ith bomb, whereas ri denotes the radius of its range.

You may choose to detonate a single bomb. When a bomb is detonated, it will detonate all bombs that lie in its range. These bombs will further detonate the bombs that lie in their ranges.

Given the list of bombs, return the maximum number of bombs that can be detonated if you are allowed to detonate only one bomb."""

from collections import defaultdict, deque

def maximumDetonation(bombs):
    n = len(bombs)
    
    # Build the graph as an adjacency list
    graph = defaultdict(list)    
    for i in range(n):
        x1, y1, r1 = bombs[i]        
        for j in range(n):
            if i == j:
                continue
            x2, y2, _ = bombs[j]                
            # Check if bomb[j] lies within the radius of bomb[i]
            if ((x2 - x1) ** 2) + ((y2 - y1) ** 2) <= r1 ** 2:
                graph[i].append(j)
                    
    def bfs(start):
        visited = {start}
        queue = deque([start])
        count = 1        
        while queue:
            node = queue.popleft()
            for neighbor in graph[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
                    count += 1            
        return count
    
    # max_detonations = 0
    # for i in range(n):
    #     max_detonations = max(max_detonations, bfs(i))
    
    # return max_detonations
    return max(bfs(i) for i in range(n))
        
                
# Example usage
bombs = [[2, 1, 3], [6, 1, 4]]
print("Maximum Bombs Detonated:", maximumDetonation(bombs))      
                    
    