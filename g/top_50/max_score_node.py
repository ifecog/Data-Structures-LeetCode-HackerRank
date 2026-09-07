"""There is an undirected graph with n nodes, numbered from 0 to n - 1.

You are given a 0-indexed integer array scores of length n where scores[i] denotes the score of node i. You are also given a 2D integer array edges where edges[i] = [ai, bi] denotes that there exists an undirected edge connecting nodes ai and bi.

A node sequence is valid if it meets the following conditions:

There is an edge connecting every pair of adjacent nodes in the sequence.
No node appears more than once in the sequence.
The score of a node sequence is defined as the sum of the scores of the nodes in the sequence.

Return the maximum score of a valid node sequence with a length of 4. If no such sequence exists, return -1."""

from collections import defaultdict


def maxScore(scores, edges):
    graph = defaultdict(list)
    
    # Build the adjacency list
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
        
    # Reduce adjacency list to keep only top 3 highest-scoring neighbors
    for node in graph:
        graph[node] = sorted(graph[node], key=lambda x: -scores[x])[:3]
        
    max_score = -1
    
    # Try forming a sequence (A -> B -> C -> D) for each edge (B, C)
    for b, c in edges:
        for a in graph[b]:
            if a == c:
                continue
            
            for d in graph[c]:
                if d == b or d == a:
                    continue
                
                score = scores[a] + scores[b] + scores[c] + scores[d]
                
                max_score = max(max_score, score)
                
    return max_score


# Example Usage:
scores = [5, 2, 9, 8, 4]  
edges = [[0, 1], [1, 2], [2, 3], [3, 4], [0, 4], [2, 4]]
print("Maximum score of valid node sequence:", maxScore(scores, edges))