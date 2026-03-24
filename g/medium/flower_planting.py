"""You have n gardens, labeled from 1 to n, and an array paths where paths[i] = [xi, yi] describes a bidirectional path between garden xi to garden yi. In each garden, you want to plant one of 4 types of flowers.

All gardens have at most 3 paths coming into or leaving it.

Your task is to choose a flower type for each garden such that, for any two gardens connected by a path, they have different types of flowers.

Return any such a choice as an array answer, where answer[i] is the type of flower planted in the (i+1)th garden. The flower types are denoted 1, 2, 3, or 4. It is guaranteed an answer exists."""

from collections import defaultdict

def gardenNoAdj(self, n: int, paths: list[list[int]]) -> list[int]:
    # Build adjacency list
    graph = defaultdict(list)
    for u, v in paths:
        graph[u - 1].append(v - 1)
        graph[v - 1].append(u - 1)
        
    res = [0] * n
    
    # Assign flowers garden by garden
    for i in range(n):
        used = set()
        
        for neighbor in graph[i]:
            if res[neighbor] != 0:
                used.add(res[neighbor])
            
            # Choose the smallest available flower
            for flower in range(1, 5):
                if flower not in used:
                    res[i] = flower
                    break
    
    return res