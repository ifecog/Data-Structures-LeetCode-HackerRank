"""There exists an undirected and unrooted tree with n nodes indexed from 0 to n - 1. You are given an integer n and a 2D integer array edges of length n - 1, where edges[i] = [ai, bi] indicates that there is an edge between nodes ai and bi in the tree. You are also given an array coins of size n where coins[i] can be either 0 or 1, where 1 indicates the presence of a coin in the vertex i.

Initially, you choose to start at any vertex in the tree. Then, you can perform the following operations any number of times: 

    Collect all the coins that are at a distance of at most 2 from the current vertex, or
    Move to any adjacent vertex in the tree.

Find the minimum number of edges you need to go through to collect all the coins and go back to the initial vertex.

Note that if you pass an edge several times, you need to count it into the answer several times."""

from collections import defaultdict, deque

def collectTheCoins(coins, edges):
    n = len(coins)
    
    # 1. Build the graph as an adjacency set
    graph = defaultdict(set)
    in_degree = [0] * n
    for u, v in edges:
        graph[u].add(v)
        graph[v].add(u)
        in_degree[u] += 1
        in_degree[v] += 1
        
    # 2. Prune leaves that have no points
    queue = deque()
    for i in range(n):
        if in_degree[i] == 1 and coins[i] == 0:
            queue.append(i)
            
    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            graph[neighbor].remove(node)
            in_degree[neighbor] -= 1
            
            if in_degree[neighbor] == 1 and coins[neighbor] == 0:
                queue.append(neighbor)
        
        graph.pop(node)
        in_degree[node] = 0
        
    # 3. Prune leaves up to 2 times
    for _ in range(2):
        leaves = [i for i in graph if in_degree[i] == 1]
        
        for node in leaves:
            for neighbor in graph[node]:
                graph[neighbor].remove(node)
                in_degree[neighbor] -= 1
                
            graph.pop(node)
            in_degree[node] = 0
            
    # 4. Remaining edges are the ones we need to walk
    remaining_edges = sum(len(neighbors) for neighbors in graph.values()) // 2
    
    return remaining_edges * 2


# Example usage
coins = [1, 0, 0, 0, 0, 1]
edges = [[0,1],[1,2],[2,3],[3,4],[4,5]]
print(collectTheCoins(coins, edges))