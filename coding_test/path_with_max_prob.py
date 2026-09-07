"""You are given an undirected weighted graph of n nodes (0-indexed), represented by an edge list where edges[i] = [a, b] is an undirected edge connecting nodes a and b with a probability of success of traversing that edge succProb[i].
Given two nodes start and end, find the path with the maximum probability of success to go from start to end and return its success probability.
If there is no path from start to end, return 0."""

import heapq
from collections import defaultdict

def maxProbability(n, edges, succProb, start, end):
    graph = defaultdict(list)
    for (u, v), p in zip(edges, succProb):
        graph[u].append((v, p))
        graph[v].append((u, p))
        
    max_heap = [(-1.0, start)] # (prob, node)
    
    # best[x] is the maximum probability found so far to reach node x starting from the start node.
    best = [0.0] * n
    best[start] = 1.0
    
    while max_heap:
        prob, node = heapq.heappop(max_heap)
        prob = -prob
        
        if node == end:
            return prob
        
        # Skip if we found better
        if prob < best[node]:
            continue
        
        for neigh, p in graph[node]:
            # new_prob_log = math.log10(prob) + math.log10(p)
            new_prob = prob * p
            
            if new_prob > best[neigh]:
                best[neigh] = new_prob
                heapq.heappush(max_heap, (-new_prob, neigh))
    
    return 0.0

n = 3
edges = [[0,1],[1,2],[0,2]]
succProb = [0.5, 0.5, 0.2]
start = 0
end = 2
print(maxProbability(n, edges, succProb, start, end))