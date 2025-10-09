"""There is an undirected graph consisting of n nodes numbered from 0 to n - 1. You are given a 0-indexed integer array vals of length n where vals[i] denotes the value of the ith node.

You are also given a 2D integer array edges where edges[i] = [ai, bi] denotes that there exists an undirected edge connecting nodes ai and bi.

A star graph is a subgraph of the given graph having a center node containing 0 or more neighbors. In other words, it is a subset of edges of the given graph such that there exists a common node for all edges.

The image below shows star graphs with 3 and 4 neighbors respectively, centered at the blue node.

The star sum is the sum of the values of all the nodes present in the star graph.

Given an integer k, return the maximum star sum of a star graph containing at most k edges."""

from collections import defaultdict

def countGoodStars(vals, edges, k):
    n = len(vals)
    graph = defaultdict(list)

    # Step 1: Build the graph
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)
        
    max_sum = float('-inf')

    # 2. Try every node as center
    for center in range(n):
        neighbors = graph[center]
        
        # Get neighbor values (only positive ones)
        pos_neighbors = [vals[nei] for nei in neighbors if vals[nei] > 0]
        
        # 3. Get k highest positive values
        pos_neighbors.sort(reverse=True)
        best_neighbors = pos_neighbors[:k]
        
        # Star sum = center  value + best k neighbor values
        current_sum = vals[center] + sum(best_neighbors)
        max_sum = max(max_sum, current_sum)
    
    return max_sum
    

# Example usage
vals = [1, 2, 3, 4, 5]
edges = [[0, 1], [0, 2], [1, 3], [1, 4]]
k = 2

# Output: 1 (node 0 forms a star with nodes 1 and 2, all having value 1)
print(countGoodStars(vals, edges, k))from collections import defaultdict

def countGoodStars(vals, edges, k):
    n = len(vals)
    graph = defaultdict(list)

    # Step 1: Build the graph
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)
        
    max_sum = float('-inf')

    # 2. Try every node as center
    for center in range(n):
        neighbors = graph[center]
        
        # Get neighbor values (only positive ones)
        pos_neighbors = [vals[nei] for nei in neighbors if vals[nei] > 0]
        
        # 3. Get k highest positive values
        pos_neighbors.sort(reverse=True)
        best_neighbors = pos_neighbors[:k]
        
        # Star sum = center  value + best k neighbor values
        current_sum = vals[center] + sum(best_neighbors)
        max_sum = max(max_sum, current_sum)
    
    return max_sum
    

# Example usage
vals = [1, 2, 3, 4, 5]
edges = [[0, 1], [0, 2], [1, 3], [1, 4]]
k = 2

# Output: 1 (node 0 forms a star with nodes 1 and 2, all having value 1)
print(countGoodStars(vals, edges, k))
        