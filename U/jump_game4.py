"""Given an array of integers arr, you are initially positioned at the first index of the array.

In one step you can jump from index i to index:

i + 1 where: i + 1 < arr.length.
i - 1 where: i - 1 >= 0.
j where: arr[i] == arr[j] and i != j.
Return the minimum number of steps to reach the last index of the array.

Notice that you can not jump outside of the array at any time."""

from collections import defaultdict, deque

def minJumps(arr):
    n = len(arr)
    if n == 1:
        return 0
    
    # 1. Build a graph: map of value -> list of indices
    graph = defaultdict(list)
    for i, val in enumerate(arr):
        graph[val].append(i)
        
    visited = set()
    queue = deque([(0, 0)]) # (index, steps)
    visited.add(0)
    
    while queue:
        i, steps = queue.popleft()
        
        if i == n - 1:
            return steps
        
        # Add (i + 1) and (i - 1) to the queue
        for neighbor in [i - 1, i + 1]:
            if 0 <= neighbor < n and neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, steps + 1))
                
        # Add all indices j where arr[j] == arr[i]
        for neighbor in graph[arr[i]]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, steps + 1))
                
        # Clear the list to prevent revisiting the same value group
        graph[arr[i]].clear()
        
    return -1

# Example usage
arr = [100,-23,-23,404,100,23,23,23,3,404]
print(minJumps(arr))