"""You are given a network of n nodes, labeled from 1 to n. You are also given times, a list of travel times as directed edges times[i] = (ui, vi, wi), where ui is the source node, vi is the target node, and wi is the time it takes for a signal to travel from source to target.

We will send a signal from a given node k. Return the minimum time it takes for all the n nodes to receive the signal. If it is impossible for all the n nodes to receive the signal, return -1."""

import heapq
from collections import defaultdict

def networkDelayTime(times, n, k):
    # Build the adjacency list
    graph = defaultdict(list)
    for u, v, w in times:
        graph[u].append((v, w))
        
    min_heap = [(0, k)] # (time, node)
    
    # Dictionary to store the shortest known time to reach each node
    dist = {} # {node: time}
    
    # Process each node in order of smallest current distance
    while min_heap:
        time, node = heapq.heappop(min_heap)
        
        # If we've already found the shortest path to this node, skip it.
        if node in dist:
            continue
        
        # Record the shortest time for this node
        dist[node] = time
        
        for neighbor, w in graph[node]:
            if neighbor not in dist:
                heapq.heappush(min_heap, (time + w, neighbor))
                
    return max(dist.values()) if len(dist) == n else -1


times = [
    [2, 1, 1],
    [2, 3, 1],
    [3, 4, 1]
]
n = 4
k = 2
print(networkDelayTime(times, n, k))


