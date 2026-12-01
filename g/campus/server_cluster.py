"""Question 1: Distributed Server Cluster Logger (Medium)
You are monitoring a distributed network of Google servers in a cluster. Each server generates a continuous stream of logs. You are given a 2D grid grid of size M × N, where each cell represents a coordinates sector.
• 0 represents an empty field.
• 1 represents an active server sector.
• 2 represents a compromised/malfunctioning server that is flooding adjacent sectors with log noise.
Every minute, any active server (1) that is directly adjacent (up, down, left, right) to a compromised server (2) becomes compromised itself due to the noise flooding.
Return the minimum number of minutes that must elapse until no more active servers can be compromised. If it is impossible to protect the remaining servers but some active servers can never be reached by the noise, return -1."""

def min_minutes_to_compromise(grid: list[list[int]]) -> int:
    """
    Calculates the minimum minutes until no more active servers can be compromised.
    Returns -1 if some active servers can never be reached by the noise.
    """
    from collections import deque
    
    if not grid or not grid[0]:
        return 0
    
    m, n = len(grid), len(grid[0])
    active_servers = 0
    
    # Approach is BFS because I am trying to find the shortest path without weight (in this case, minimum time)
    # Add all compromised servers to the deque()
    
    queue = deque()
    for i in range(m):
        for j in range(n):
            if grid[i][j] == 2:
                queue.append((i, j, 0))
            elif grid[i][j] == 1:
                active_servers += 1
    
    min_time = 0
    while queue:
        i, j, time = queue.popleft()
        min_time = max(min_time, time)
        
        for di, dj in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            ni, nj = i + di, j + dj
            if 0 <= ni < m and 0 <= nj < n and grid[ni][nj] == 1:
                grid[ni][nj] = 2
                active_servers -= 1
                queue.append((ni, nj, time + 1))

    return min_time if active_servers == 0 else -1

grid = [[2,1,1],[1,1,0],[0,1,1]]
print(f"Minutes elapsed (Q1): {min_minutes_to_compromise(grid)}")


"""Question 2: Follow-Up Variation (Medium/Hard)
The cluster architecture changes. The grid can now be infinite, and you are given the initial coordinates of only the compromised servers and healthy servers as an array of pairs instead of a fixed matrix. Additionally, servers can now communicate diagnostically via diagonal connections as well if they are within a distance threshold.
How does your processing algorithm scale if the grid boundaries disappear, and how do you prevent memory exhaustion?"""


def infinite_cluster_strategy(healthy_servers: list[tuple[int]], compromised_servers: list[tuple[int]], threshold: int) -> int:
    """
    Architectural approach for an infinite grid with diagonal scaling and threshold rules.
    
    How the algorithm changes:
    Instead of just a m x n graph, we'll switch to sparse graph. Also, neighbors are not the 4 coordinate points anymore. Rather, their distances (euclidean) will be calculated and d <= threshold will hold as nejghbors
    
    I'll switch to multi-source bfs  
    
    To prevent memory exhaustion, I'll track healthy and compromised servers each with tracking sets only storing their respective coordinates
    """
    import math
    from collections import deque
    
    healthy_set = set(healthy_servers)
    if not healthy_set:
        return 0
    
    queue = deque([(i, j, 0) for i, j in compromised_servers])
    visited = set(compromised_servers)
    
    max_time = 0
    
    while queue:
        i, j, time = queue.popleft()
        max_time = max(max_time, time)
        
        compromised = []
        for hi, hj in healthy_set:
            if math.sqrt((hi - i)**2 + (hj - j) ** 2) <= threshold:
                compromised.append([hi, hj])
        
        for hi, hj in compromised:
            healthy_set.remove((hi, hj))
            visited.add((hi, hj))
            queue.append((hi, hj, time + 1))
            
    return max_time if len(healthy_set) == 0 else -1   



# --- Example Usage ---
initial_compromised = [(0, 0), (1, 5)]
initial_healthy = [(0, 1), (1, 1), (2, 2)]
communication_threshold = 2

print(f"Infinite cluster outcome (Q2): {infinite_cluster_strategy(initial_healthy, initial_compromised, communication_threshold)}")